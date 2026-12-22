# GPU (PyTorch)

The `phyelds-gpu` package runs phyelds programs on many devices at once, as tensors with a
row per device, on a CPU or on a GPU: the same `@aggregate` programs and the same standard
libraries, without changes.

```bash
pip install phyelds-gpu
```

It installs a compatible phyelds release and PyTorch; for a GPU, install the build of
PyTorch for it first, as [pytorch.org](https://pytorch.org/get-started/locally/) explains.

---

## How it works

phyelds writes the calculus once, on the operations of an engine
(`phyelds.vm.Engine`): reading and writing the state, sending, gathering what the
neighbors sent, choosing a branch. A `MutableEngine` runs them for one device;
`phyelds.gpu.BatchEngine` runs them for a batch of devices, with tensors:

- **Values**: each value of the program holds a row per device. A sensor is a tensor with
  a row per device, or one value for all of them. Rows align from the left: where a
  number of a device meets a vector of it, in a field, a fold, a branch or the state, the
  number repeats along the vector, and the vector keeps its type, as on a device of its own. So
  `exchange(0.0)` can carry vectors, and `received.sum()` adds them from zero.
- **Neighborhoods**: `neighbors` and `exchange` give a `BatchField`: a value of each
  device, and one on each edge into it. It has the operations of `NeighborhoodField`, run
  for all the devices together. Sent through `exchange`, a field addresses each neighbor
  the value on the edge from it, or the default of the field if it has none there.
- **Branches**: `@aggregate` rewrites the `if` statements, the conditional expressions,
  `and`, `or`, `not`, `bool`, `min` and `max` for a batch engine. Each side runs for the
  devices taking it, with the alignment it has on a device of its own, and the values merge
  after it. `float(value)` gives the numbers of the devices as floats.
- **The graph**: `radius_topology(positions, radius)` links the devices within `radius`,
  through a uniform grid on the tensors; `GraphTopology.from_neighbors` takes a mapping of
  neighbors instead.

The results, round by round, are those of the same program on each device on its own: the
tests of the package check it against `SynchronousRuntime`, `AsynchronousRuntime` and the
wavefront runtime of phyelds.

---

## Synchronous rounds

`BatchSynchronousRuntime` runs a program on every device at once, one synchronous round at
a time: in a round, each device reads what its neighbors sent in the previous one, as
[`SynchronousRuntime`](index.md#parallel-rounds) does.

```python
--8<-- "gpu.py:program"
```

```python
--8<-- "gpu.py:world"
```

```python
--8<-- "gpu.py:synchronous"
```

Each result has a row per device: `distances[i]` is the distance of device `i`, and
`counts[0]` the number of devices that reach the source, counted at the source.

### Devices that move

`run_round` takes the graph of the round, for devices that move: from that round on, each
device hears the neighbors of the new graph.

```python
--8<-- "gpu.py:moving"
```

What a device sends to all its neighbors reaches those of the new graph at once, as in
`SynchronousRuntime`, which reads what every current neighbor sent in the previous round.
What is kept along an edge, a field kept as state or a value addressed to one neighbor,
stays only if the new graph keeps the edge: a neighbor that has just arrived reads the
default of the field. The graph must link the same devices.

### Resetting some devices

`reset(devices)` forgets the state, the messages and the outputs of some devices, as if
they joined now, and leaves the others as they are: a host that runs many environments in
one batch resets one of them, its rows, without touching the rest. The others stop
hearing what those devices sent, as when devices leave `SynchronousRuntime` and come back.
`reset()` with no devices forgets every one. A device to keep out of the system for a
while is one without edges in the graph of the round.

---

## Wavefronts

`BatchWavefrontRuntime` gives each device a clock of its own, and the messages a channel
with delays and losses, as the [wavefront simulation](../reference/experimental.md#phyelds.experimental.wavefront)
of `phyelds.experimental` does, with the same `Clock` and `Channel` objects: it runs
together, in a wavefront, the devices that do not depend on each other.

```python
--8<-- "gpu.py:wavefronts"
```

With no delay, the results are those of running the rounds one at a time in time order;
with a delay, or a `window`, more devices run together, up to every device on aligned
clocks. The whole example is
[`docs/examples/gpu.py`](https://github.com/phyelds/phyelds/blob/master/docs/examples/gpu.py).

`step` and `run_until` also take the graph, for devices that move: `run_until` takes one
graph, or a function giving the graph at a time, read at the time of each wavefront, as
`WavefrontRuntime` reads its neighbors. A wavefront is picked, read and sent on the graph
of its time. A message already in flight on an edge that goes away waits on its link: it is
heard if the edge comes back, within the `retention` of the channel. A link is dropped
once its last message is older than the retention; without one, links stay.

---

## What a program can do on a batch

Most programs run unchanged. A batch engine adds a few rules, all checked at run time:

- **Branches inside loops, `with` and `try`** stay plain Python: their conditions need a
  single truth value, the same for every device. A condition with a value per device
  there raises `TypeError`.
- **Callbacks of fields compute elementwise**: `map`, `any` or `count_matching` get
  tensors with a row per entry. Pass the values of the device as arguments of `map`, not
  in a closure: `parents.map(operator.eq, local_id())`, not
  `parents.map(lambda parent: parent == my_id)`.
- **Folds** take `operator.add`, `operator.mul`, `max`, `min`, and, on booleans,
  `operator.or_` and `operator.and_`; any other function raises `TypeError`.
- **Arithmetic on the values of the devices** is torch's, which aligns shapes from the
  right: a number of each device (`[N]`) times a vector of each (`[N, D]`) raises an
  error, or mixes devices when `N` equals `D`. Combine them through a field, or in a
  function of the device that knows its values.
- **`None` is NaN**: a device for which a branch returns nothing gets NaN, which, as
  `None`, equals nothing.
- **A variable left as different functions** by the branches of an `if` cannot be used
  after it: using it raises `TypeError`.
- **The fields a device sends** through `exchange` come from `neighbors` and `exchange`,
  through the operations of fields: `send(received + ids)`, or
  `send(ids.map(operator.eq, parent))` to tell only the parent. A `NeighborhoodField` built
  from a dictionary has no rows: the collection strategies that build one,
  `point_to_point` and `multi_path`, do not run on a batch.
- **Spreading** runs with its default strategy: `distance_to`, `cast_from`, `broadcast` and
  `distance_between` spread numbers from the nearest source. The accumulation of
  `cast_from` computes elementwise, as any callback; the `path_coherent` strategy, which
  carries whole paths, does not run on a batch.
- **State is numbers**: a tuple of numbers is a vector of each device, so a program keeps
  apart, in values of their own, what it would unpack. Hence `channel`, `gossip_mean`,
  `any_node`, the operators of `logic` and those of `time` run on a batch.
- **Random numbers** come from `local_random()`, which draws one for each device, with
  torch's generator (`torch.manual_seed`): `random.random()` would draw one for all of
  them. `elect_leader` and `elect_leaders` draw with it, and run on a batch.
- **Not on a batch yet**: `stabilizing_gossip` and `time_replicated_gossip` (which align on
  a value of each device), `path_coherent_gossip` and `summarize` (a fold with any
  function).

Not supported yet: metric distances (`neighbors_distances`, which compares positions with
`math.dist`), and devices joining or leaving.

---

## Performance

A gradient, a gossip and a count, in synchronous rounds on a CPU (an Intel Core i9-14900KF),
about 8 neighbors per device:

| Devices | phyelds `SynchronousRuntime` | `BatchSynchronousRuntime` |
|---:|---:|---:|
| 1,000 | 20,600 device-rounds/s | 270,000 device-rounds/s |
| 10,000 | 20,000 device-rounds/s | 1,430,000 device-rounds/s |
| 100,000 | | 3,270,000 device-rounds/s |

In wavefronts each step still scans every device and every edge, whatever the size of the
wavefront: faster steps for small wavefronts are on the way.
