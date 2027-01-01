"""
Synchronous rounds of every device at once, on a torch device: in each round, what the rounds
of each device on its own compute.
"""
import gc
import math
import operator
import random

import pytest
import torch

from phyelds.calculus import aggregate, exchange, neighbors, remember
from phyelds.libraries.collect import collect_or, count_nodes, sum_values
from phyelds.libraries.device import local_id, sense, store
from phyelds.libraries.distances import hops_distance
from phyelds.libraries.gossip import gossip_max, gossip_mean
from phyelds.libraries.leader_election import breaking_using_uids, elect_leader
from phyelds.libraries.spreading import (
    broadcast, cast_from, channel, distance_between, distance_to,
)
from phyelds.libraries.time import counter, has_changed, periodic_impulse, timer
from phyelds.libraries.utils import local_random
from phyelds.vm.synchronous import SynchronousRuntime
from phyelds.gpu import BatchEngine, BatchSynchronousRuntime, GraphTopology, radius_topology

DEVICES = ["cpu", "cuda"] if torch.cuda.is_available() else ["cpu"]
COUNT, ROUNDS = 60, 8


@aggregate
def libraries():
    potential = distance_to(sense("source"))
    return (
        potential,
        gossip_max(local_id()),
        count_nodes(potential),
        sum_values(potential, sense("value")),
        collect_or(potential, sense("value") == 3),
    )


@aggregate
def branches():
    value = sense("value")
    if value > 2:
        total = neighbors(value).sum()
    elif value > 1:
        total = 0
    else:
        total = neighbors(1).sum(include_self=False)
    count, set_count = remember(0)
    set_count(count + 1)
    store("total", total)
    return total, count


@aggregate
def early_returns():
    value = sense("value")
    if value > 2:
        return neighbors(value).max()
    shared = neighbors(-value).min()
    if value > 1:
        return shared
    return shared - 1


@aggregate
def expressions():
    value = sense("value")
    small = 0 if value < 2 else 1
    both = value > 1 and neighbors(value).max()
    negated = not value
    return small, both, negated, max(value, 2), min(value, 2, 1)


@aggregate
def state_in_branches():
    value = sense("value")
    if value % 2 == 0:
        count, set_count = remember(0)
        total = set_count(count + value)
    else:
        total, _, send = exchange(value)
        total = send(total + 1)
    return total


@aggregate
def addressed_exchange():
    ids = neighbors(local_id())
    _, received, send = exchange(0)
    send(received + ids)  # each neighbor gets its own entry, or the id of the sender
    return received.sum()


@aggregate
def addressed_in_branches():
    value = sense("value")
    ids = neighbors(local_id())
    _, received, send = exchange(0)
    count, set_count = remember(0)
    turn = (set_count(count + 1) + value) % 3
    if turn == 0:
        send(received + ids if value > 1 else value)  # a field on some devices, a value on others
    elif turn == 1:
        send(value)
    # On the last turn the device sends again what it keeps: a field or a value.
    return received.sum()


@aggregate
def truth_values():
    value = sense("value")
    return bool(value), neighbors(bool(value > 1)).all(), not bool(value)


@aggregate
def floats():
    value = sense("value")
    return float(value), float(value > 1) / 2, neighbors(float(value)).sum() / 3


@aggregate
def spreading():
    source = sense("source")
    return (
        broadcast(source, sense("value")),
        cast_from(source, sense("value"), lambda value: value + 1),
        cast_from(source, 0.0, lambda from_source, edge, value: value + edge),
        distance_between(source, sense("value") == 3),
    )


@aggregate
def numeric_state():
    rounds = counter()
    return (
        channel(sense("source"), sense("value") == 3, 0.5),
        gossip_mean(sense("value")),
        timer(3.0, clock=rounds),
        periodic_impulse(2.0, clock=rounds),
        has_changed(sense("value") + rounds // 2),
    )


@aggregate
def election():
    uid = (sense("value") / 4, local_id())
    return breaking_using_uids(uid, 3.0, hops_distance())


PROGRAMS = [
    libraries, branches, early_returns, expressions, state_in_branches, addressed_exchange,
    addressed_in_branches, truth_values, floats, spreading,
    numeric_state, election,
]


def _world(device: str):
    rng = random.Random(11)
    positions = [(rng.uniform(0.0, 6.0), rng.uniform(0.0, 6.0)) for _ in range(COUNT)]
    topology = radius_topology(torch.tensor(positions, dtype=torch.float64, device=device), 1.4)
    values = [device_id % 4 for device_id in range(COUNT)]
    sensors = {
        device_id: {"source": device_id == 0, "value": values[device_id]}
        for device_id in range(COUNT)
    }
    batch_sensors = {
        "source": torch.arange(COUNT, device=device) == 0,
        "value": torch.tensor(values, device=device),
    }
    return topology, sensors, batch_sensors


def _per_device(result, count: int) -> dict:
    """The result of each device, as Python values; NaN, as on a batch engine, is ``None``."""
    def plain(value, index):
        if isinstance(value, tuple):
            return tuple(plain(item, index) for item in value)
        if isinstance(value, torch.Tensor):
            item = value[index].item()
            return None if isinstance(item, float) and math.isnan(item) else item
        return value
    return {index: plain(result, index) for index in range(count)}


@pytest.mark.parametrize("device", DEVICES)
@pytest.mark.parametrize("program", PROGRAMS, ids=lambda program: program.__name__)
def test_batch_runtime_computes_in_each_round_what_each_device_computes_alone(program, device):
    topology, sensors, batch_sensors = _world(device)
    alone = SynchronousRuntime(program)
    together = BatchSynchronousRuntime(program, topology)

    for _ in range(ROUNDS):
        expected = alone.run_round(sensors, topology.to_neighbors())

        actual = _per_device(together.run_round(batch_sensors), COUNT)

        assert actual == expected


def _moving_graphs(device: str):
    """The graph of each round, as devices wander from the positions of ``_world``."""
    rng = random.Random(5)
    positions = [(rng.uniform(0.0, 6.0), rng.uniform(0.0, 6.0)) for _ in range(COUNT)]
    for _ in range(ROUNDS):
        positions = [(x + rng.gauss(0.0, 0.5), y + rng.gauss(0.0, 0.5)) for x, y in positions]
        yield radius_topology(torch.tensor(positions, dtype=torch.float64, device=device), 1.4)


@pytest.mark.parametrize("device", DEVICES)
@pytest.mark.parametrize("program", PROGRAMS, ids=lambda program: program.__name__)
def test_batch_runtime_computes_what_each_device_computes_alone_on_a_graph_that_moves(
    program, device
):
    first, sensors, batch_sensors = _world(device)
    alone = SynchronousRuntime(program)
    together = BatchSynchronousRuntime(program, first)

    for topology in _moving_graphs(device):
        expected = alone.run_round(sensors, topology.to_neighbors())

        actual = _per_device(together.run_round(batch_sensors, topology=topology), COUNT)

        assert actual == expected


@pytest.mark.parametrize("program", PROGRAMS, ids=lambda program: program.__name__)
def test_batch_runtime_computes_what_each_device_computes_alone_when_every_edge_goes_and_comes(
    program
):
    world, sensors, batch_sensors = _world("cpu")
    others = next(_moving_graphs("cpu"))
    nobody = GraphTopology.empty(COUNT)
    alone = SynchronousRuntime(program)
    together = BatchSynchronousRuntime(program, world)

    for topology in [world, nobody, world, others, nobody, nobody, others]:
        expected = alone.run_round(sensors, topology.to_neighbors())

        actual = _per_device(together.run_round(batch_sensors, topology=topology), COUNT)

        assert actual == expected


def test_batch_runtime_refuses_a_graph_of_another_number_of_devices():
    world, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(branches, world)

    with pytest.raises(ValueError, match="devices"):
        together.run_round(batch_sensors, topology=GraphTopology.empty(COUNT + 1))


def test_batch_runtime_addresses_the_default_of_a_field_to_a_neighbor_its_sender_does_not_hear():
    rng = random.Random(3)
    count = 12
    heard = {
        device: [other for other in range(count) if other != device and rng.random() < 0.3]
        for device in range(count)
    }
    topology = GraphTopology.from_neighbors(heard)
    alone = SynchronousRuntime(addressed_exchange)
    together = BatchSynchronousRuntime(addressed_exchange, topology)

    for _ in range(ROUNDS):
        expected = alone.run_round({device: {} for device in range(count)}, heard)

        actual = _per_device(together.run_round({}), count)

        assert actual == expected


def test_batch_runtime_keeps_the_outputs_of_each_device():
    topology, sensors, batch_sensors = _world("cpu")
    alone = SynchronousRuntime(branches)
    together = BatchSynchronousRuntime(branches, topology)

    for _ in range(3):
        alone.run_round(sensors, topology.to_neighbors())
        together.run_round(batch_sensors)

    values, stored = together.outputs["total"]
    assert stored.all()
    assert values.tolist() == [alone.outputs[device_id]["total"] for device_id in range(COUNT)]


def test_batch_runtime_frees_the_engine_of_a_round_without_the_garbage_collector():
    topology, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(branches, topology)
    gc.collect()
    gc.disable()
    try:
        together.run_round(batch_sensors)

        engines = [kept for kept in gc.get_objects() if type(kept) is BatchEngine]
    finally:
        gc.enable()

    assert not engines


def test_batch_runtime_forgets_every_device_on_reset():
    topology, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(branches, topology)
    first = together.run_round(batch_sensors)
    together.run_round(batch_sensors)

    together.reset()

    assert torch.equal(together.run_round(batch_sensors)[1], first[1])


RESET = [3, 7, 8, 20, 41]


def _without(neighbors: dict, devices: list[int]) -> dict:
    """``neighbors`` with ``devices`` linked to nobody."""
    return {
        device: [] if device in devices else [other for other in peers if other not in devices]
        for device, peers in neighbors.items()
    }


@pytest.mark.parametrize("device", DEVICES)
@pytest.mark.parametrize("program", PROGRAMS, ids=lambda program: program.__name__)
def test_batch_runtime_resets_some_devices_as_devices_that_leave_and_join_again(program, device):
    world, sensors, batch_sensors = _world(device)
    heard = world.to_neighbors()
    isolated = GraphTopology.from_neighbors(_without(heard, RESET), device=device)
    alone = SynchronousRuntime(program)
    together = BatchSynchronousRuntime(program, world)
    for _ in range(3):
        alone.run_round(sensors, heard)
        together.run_round(batch_sensors)
    # A round without them: they leave the per-device runtime, and hear nobody in the batch.
    alone.run_round({d: s for d, s in sensors.items() if d not in RESET}, _without(heard, RESET))
    together.run_round(batch_sensors, topology=isolated)

    together.reset(torch.tensor(RESET, device=device))

    for _ in range(ROUNDS):
        expected = alone.run_round(sensors, heard)
        actual = _per_device(together.run_round(batch_sensors, topology=world), COUNT)
        assert actual == expected


def test_batch_runtime_forgets_the_outputs_of_the_devices_it_resets():
    world, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(branches, world)
    together.run_round(batch_sensors)

    together.reset(torch.tensor(RESET))

    _, stored = together.outputs["total"]
    assert torch.nonzero(~stored).squeeze(-1).tolist() == RESET


def test_batch_runtime_changes_nothing_when_it_resets_no_device():
    world, _, batch_sensors = _world("cpu")
    reset, kept = BatchSynchronousRuntime(branches, world), BatchSynchronousRuntime(branches, world)
    for runtime in (reset, kept):
        runtime.run_round(batch_sensors)

    reset.reset(torch.tensor([], dtype=torch.int64))

    assert torch.equal(reset.run_round(batch_sensors)[1], kept.run_round(batch_sensors)[1])


def test_batch_runtime_forgets_every_device_when_it_resets_them_all():
    world, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(branches, world)
    first = together.run_round(batch_sensors)
    together.run_round(batch_sensors)

    together.reset(torch.arange(COUNT))

    assert torch.equal(together.run_round(batch_sensors)[1], first[1])


@pytest.mark.parametrize("ids", [[COUNT], [-1]])
def test_batch_runtime_refuses_to_reset_devices_it_does_not_have(ids):
    world, _, _ = _world("cpu")
    together = BatchSynchronousRuntime(branches, world)

    with pytest.raises(ValueError, match="devices"):
        together.reset(torch.tensor(ids))


def _increment(value):
    return value + 1


def _decrement(value):
    return value - 1


@aggregate
def function_chosen_in_branches():
    if sense("value") > 1:
        step = _increment
    else:
        step = _decrement
    return step(0)


def test_batch_runtime_refuses_a_function_that_differs_from_device_to_device():
    topology, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(function_chosen_in_branches, topology)

    with pytest.raises(TypeError, match="after the if"):
        together.run_round(batch_sensors)


@aggregate
def vectors_from_numbers():
    vector = sense("vector")
    _, received, send = exchange(0.0)  # numbers at first, vectors once the neighbors send them
    total = received.with_local(vector).sum()
    send(neighbors(local_id()).map(operator.lt, local_id()) * total)  # a number of each edge
    kept, set_kept = remember(0.0)
    return total, set_kept(neighbors(vector).sum(start=kept))


@pytest.mark.parametrize("device", DEVICES)
def test_batch_runtime_aligns_numbers_of_the_devices_with_their_vectors_as_each_device_does(device):
    topology, sensors, batch_sensors = _world(device)
    vectors = torch.arange(COUNT * 3, dtype=torch.float64, device=device).view(COUNT, 3) % 5
    for device_id in range(COUNT):
        sensors[device_id]["vector"] = vectors[device_id]
    batch_sensors["vector"] = vectors
    alone = SynchronousRuntime(vectors_from_numbers)
    together = BatchSynchronousRuntime(vectors_from_numbers, topology)

    for _ in range(ROUNDS):
        expected = alone.run_round(sensors, topology.to_neighbors())

        actual = together.run_round(batch_sensors)

        for index in range(2):
            rows = torch.stack([torch.as_tensor(expected[device_id][index], dtype=torch.float64,
                                                device=device).expand(3)
                                for device_id in range(COUNT)])
            assert torch.equal(actual[index].to(torch.float64), rows)


@pytest.mark.parametrize("device", DEVICES)
def test_batch_runtime_keeps_the_type_of_vectors_that_start_from_numbers_as_each_device_does(device):
    topology, sensors, batch_sensors = _world(device)
    vectors = torch.ones(COUNT, 3, dtype=torch.float32, device=device)
    for device_id in range(COUNT):
        sensors[device_id]["vector"] = vectors[device_id]
    batch_sensors["vector"] = vectors
    alone = SynchronousRuntime(vectors_from_numbers)
    together = BatchSynchronousRuntime(vectors_from_numbers, topology)

    for _ in range(ROUNDS):
        expected = alone.run_round(sensors, topology.to_neighbors())

        actual = together.run_round(batch_sensors)

        assert [value.dtype for value in actual] == [value.dtype for value in expected[0]]


@aggregate
def _drawn_once():
    value, _ = remember(local_random())
    return value


def test_batch_runtime_draws_a_random_number_for_each_device():
    topology, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(_drawn_once, topology)

    first = together.run_round(batch_sensors)
    second = together.run_round(batch_sensors)

    assert first.unique().numel() == COUNT
    assert bool(((first >= 0.0) & (first < 1.0)).all())
    assert torch.equal(first, second)


def test_batch_runtime_elects_leaders_that_lead_themselves_with_a_random_number_for_each_device():
    torch.manual_seed(0)
    topology, _, batch_sensors = _world("cpu")
    together = BatchSynchronousRuntime(lambda: elect_leader(3.0), topology)

    for _ in range(3 * ROUNDS):
        leaders = together.run_round(batch_sensors)

    followed = leaders[~leaders.isnan()].long()  # NaN: no leader, as None on a device
    assert torch.equal(leaders[followed].long(), followed)
    assert 1 < followed.unique().numel() < COUNT
