## [10.7.0](https://github.com/phyelds/phyelds/compare/10.6.0...10.7.0) (2026-12-22)

### Features

* **libraries:** run time, gossip, logic and leader election on a batch ([#128](https://github.com/phyelds/phyelds/issues/128)) ([272587a](https://github.com/phyelds/phyelds/commit/272587ade29808f9b8f12c37f9c64ab132627990))
* **spreading:** run cast_from with the operations of fields, also on a batch ([#127](https://github.com/phyelds/phyelds/issues/127)) ([e723b7b](https://github.com/phyelds/phyelds/commit/e723b7b080cd5c4fd4e75d50d3cfc5e0aa45447c))

### Build and continuous integration

* **deps-dev:** bump the npm group with 2 updates ([#126](https://github.com/phyelds/phyelds/issues/126)) ([2a578b8](https://github.com/phyelds/phyelds/commit/2a578b85884905e284815976ff8bbad5875545db))

## [10.6.0](https://github.com/phyelds/phyelds/compare/10.5.1...10.6.0) (2026-12-14)

### Features

* **experimental:** let a state machine be an attribute of a class ([#125](https://github.com/phyelds/phyelds/issues/125)) ([47196e3](https://github.com/phyelds/phyelds/commit/47196e3b2dc4e2984819ca5aafba4f46d358a173))

### Build and continuous integration

* **deps-dev:** bump the npm group across 1 directory with 2 updates ([#124](https://github.com/phyelds/phyelds/issues/124)) ([3cd1d6e](https://github.com/phyelds/phyelds/commit/3cd1d6e0ce8644060929f579f21f8d2b50a6833a))

## [10.5.1](https://github.com/phyelds/phyelds/compare/10.5.0...10.5.1) (2026-12-08)

### Bug Fixes

* **gpu:** combine numbers and vectors of the devices as a device does ([#122](https://github.com/phyelds/phyelds/issues/122)) ([70eb8bd](https://github.com/phyelds/phyelds/commit/70eb8bd55737c66380fdbc914a20c99bd10b0910))

### Build and continuous integration

* **deps-dev:** bump cross-spawn from 7.0.6 to 7.1.2 ([#121](https://github.com/phyelds/phyelds/issues/121)) ([377cb8b](https://github.com/phyelds/phyelds/commit/377cb8bc026005c1364e06afd7ab9d83f9ba668c))
* **deps-dev:** bump filelock from 4.2.4 to 4.3.0 ([#120](https://github.com/phyelds/phyelds/issues/120)) ([939dfea](https://github.com/phyelds/phyelds/commit/939dfea713659d71d1e3a6b22a98efd3594e8f17))

## [10.5.0](https://github.com/phyelds/phyelds/compare/10.4.0...10.5.0) (2026-11-30)

### Features

* **gpu:** reset some devices of a batch synchronous runtime ([#111](https://github.com/phyelds/phyelds/issues/111)) ([06d92aa](https://github.com/phyelds/phyelds/commit/06d92aa40ed20327fba761e58bfeee70e277e559)), closes [#108](https://github.com/phyelds/phyelds/issues/108) [#108](https://github.com/phyelds/phyelds/issues/108)
* **gpu:** run synchronous rounds on a graph that changes between rounds ([#110](https://github.com/phyelds/phyelds/issues/110)) ([373987a](https://github.com/phyelds/phyelds/commit/373987a94d1f7e59c4f2f72a1c12df98003a34e2))
* **gpu:** run wavefronts on a graph that changes over time ([#112](https://github.com/phyelds/phyelds/issues/112)) ([41ba46f](https://github.com/phyelds/phyelds/commit/41ba46f01f71f23582df7506a0f86fbfb65cca71)), closes [#106](https://github.com/phyelds/phyelds/issues/106) [#106](https://github.com/phyelds/phyelds/issues/106)

### Performance improvements

* **gpu:** search half the cells around each cell in radius_topology ([#113](https://github.com/phyelds/phyelds/issues/113)) ([09a3dce](https://github.com/phyelds/phyelds/commit/09a3dce5a92d478ee85cfe3fd08f353b062d7889)), closes [#107](https://github.com/phyelds/phyelds/issues/107) [#107](https://github.com/phyelds/phyelds/issues/107) [#107](https://github.com/phyelds/phyelds/issues/107) [#107](https://github.com/phyelds/phyelds/issues/107)

### Build and continuous integration

* **deps-dev:** bump the npm group with 2 updates ([#117](https://github.com/phyelds/phyelds/issues/117)) ([ef85cdb](https://github.com/phyelds/phyelds/commit/ef85cdbed19d126fe61bc8e80bcf46b4fb0c3bac))
* run semantic release on node 26.13, as its plugins require ([#118](https://github.com/phyelds/phyelds/issues/118)) ([21bbf8a](https://github.com/phyelds/phyelds/commit/21bbf8a15e45cbb3a4fd96d55d0dd7f920f9d748))

## [10.4.0](https://github.com/phyelds/phyelds/compare/10.3.0...10.4.0) (2026-11-23)

### Features

* **ros2:** run aggregate programs on gazebo robots ([#102](https://github.com/phyelds/phyelds/issues/102)) ([db578bf](https://github.com/phyelds/phyelds/commit/db578bfd8556e8f9cd245edc99f6eb292691e456)), closes [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100)
* **ros2:** run aggregate programs on ROS 2 robots ([#101](https://github.com/phyelds/phyelds/issues/101)) ([5483c30](https://github.com/phyelds/phyelds/commit/5483c30a96f75f444dc7111f538928f7b5fbd946)), closes [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100) [#100](https://github.com/phyelds/phyelds/issues/100)

### Build and continuous integration

* **deps-dev:** bump the npm group with 2 updates ([#115](https://github.com/phyelds/phyelds/issues/115)) ([da640ae](https://github.com/phyelds/phyelds/commit/da640ae72fe5de43a6eacdf591239e59ebb28600))

## [10.3.0](https://github.com/phyelds/phyelds/compare/10.2.0...10.3.0) (2026-11-16)

### Features

* **gpu:** support anisotropic exchange in batch runtimes ([#99](https://github.com/phyelds/phyelds/issues/99)) ([50f5f2c](https://github.com/phyelds/phyelds/commit/50f5f2cf4b59eeb87363dc761edf23440dd9dbfd)), closes [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98) [#98](https://github.com/phyelds/phyelds/issues/98)

## [10.2.0](https://github.com/phyelds/phyelds/compare/10.1.0...10.2.0) (2026-11-13)

### Features

* **calculus:** rewrite aggregate functions for vectorized engines ([#91](https://github.com/phyelds/phyelds/issues/91)) ([3df21ec](https://github.com/phyelds/phyelds/commit/3df21ecdaf9abdc6b10ab2f90214b8ef61cb3c21)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)
* **data:** pass device values to map and restrict fields for batch engines ([#92](https://github.com/phyelds/phyelds/issues/92)) ([a65dd9b](https://github.com/phyelds/phyelds/commit/a65dd9bf779c78fa75b60a4572941e1a55a7872a)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)
* **experimental:** add the wavefront simulation with clocks and channels ([#87](https://github.com/phyelds/phyelds/issues/87)) ([bb3f89d](https://github.com/phyelds/phyelds/commit/bb3f89df95b53705ca167ab29c55660a93dd2b54)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)
* **gpu:** add the communication graph of devices as tensors ([#89](https://github.com/phyelds/phyelds/issues/89)) ([62fbbb3](https://github.com/phyelds/phyelds/commit/62fbbb31b284a2668b7a72a4aaab2507339db043)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)
* **gpu:** run aggregate programs on every device at once ([#93](https://github.com/phyelds/phyelds/issues/93)) ([661347a](https://github.com/phyelds/phyelds/commit/661347aa43ed512b5472e73917eaa0e94943bbc0)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)
* **gpu:** run wavefronts of devices on a torch device ([#94](https://github.com/phyelds/phyelds/issues/94)) ([06f7a36](https://github.com/phyelds/phyelds/commit/06f7a36a77ab0bbe16a312e2964de98f9f63a211)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)
* **vm:** let engines read state, build neighbor fields and branch ([#90](https://github.com/phyelds/phyelds/issues/90)) ([1ff6da6](https://github.com/phyelds/phyelds/commit/1ff6da6587dd00197b45dc4b086ae9b453f6a8be)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)

### Documentation

* **gpu:** document and release the PyTorch backend ([#95](https://github.com/phyelds/phyelds/issues/95)) ([68fcb46](https://github.com/phyelds/phyelds/commit/68fcb46222459797f7d1e7e65378c894eced3fb2)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)

### Build and continuous integration

* check pull requests to any branch, for stacked pull requests ([#96](https://github.com/phyelds/phyelds/issues/96)) ([fe1bd8c](https://github.com/phyelds/phyelds/commit/fe1bd8cd14c4d70f5d2ac0625f68132f34d6ff3c))

## [10.1.0](https://github.com/phyelds/phyelds/compare/10.0.4...10.1.0) (2026-11-12)

### Features

* **data:** add with_local and use the public field api in libraries ([#86](https://github.com/phyelds/phyelds/issues/86)) ([1a9f228](https://github.com/phyelds/phyelds/commit/1a9f22844d06c3c42e50ae4d3daa48f11343104f)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)

## [10.0.4](https://github.com/phyelds/phyelds/compare/10.0.3...10.0.4) (2026-11-12)

### Performance improvements

* **vm:** speed up compact paths, engine rounds and sorted fields ([#84](https://github.com/phyelds/phyelds/issues/84)) ([35c4790](https://github.com/phyelds/phyelds/commit/35c479051ef11946c2d1a3e8958fce81c96077dc)), closes [#37](https://github.com/phyelds/phyelds/issues/37)

## [10.0.3](https://github.com/phyelds/phyelds/compare/10.0.2...10.0.3) (2026-11-12)

### Performance improvements

* **simulator:** index adaptive_range and k_nearest_neighbors ([#83](https://github.com/phyelds/phyelds/issues/83)) ([e0d9c09](https://github.com/phyelds/phyelds/commit/e0d9c09f2f7271621a06c556273280d64b2d4da3)), closes [#37](https://github.com/phyelds/phyelds/issues/37)

## [10.0.2](https://github.com/phyelds/phyelds/compare/10.0.1...10.0.2) (2026-11-12)

### Performance improvements

* **simulator:** write csv metrics with csv and drop pandas ([#82](https://github.com/phyelds/phyelds/issues/82)) ([5f46457](https://github.com/phyelds/phyelds/commit/5f4645786b39e8b1ea0830eb89e5cc3f0c3a2371)), closes [#37](https://github.com/phyelds/phyelds/issues/37)

## [10.0.1](https://github.com/phyelds/phyelds/compare/10.0.0...10.0.1) (2026-11-10)

### Documentation

* **assets:** redraw the remember figure with the (value, update) order ([#81](https://github.com/phyelds/phyelds/issues/81)) ([db57167](https://github.com/phyelds/phyelds/commit/db571672bba2b4dd12dd6e6a964257e77437a365))

## [10.0.0](https://github.com/phyelds/phyelds/compare/9.5.2...10.0.0) (2026-11-10)

### ⚠ BREAKING CHANGES

* **calculus:** distance_to returns a float, not a State, with the default strategy
* **calculus:** gossip, gossip_max, gossip_min and any_node return the value, not a State, with the default, monotonic and time-replicated strategies
* **calculus:** exchange returns (local, field, send) instead of (set_field, field)

* feat(calculus)!: return plain values and update from remember
* **calculus:** remember returns (value, set_state) with a plain value instead of (set_state, State), and State is removed

* docs: update state, exchange and micropython documentation

* chore(deps): update poetry.lock after removing wrapt

* test(libraries): cover all past-ctl scopes and simplify ast unpack check

### Features

* **calculus:** return plain values from remember and (local, field, send) from exchange ([#79](https://github.com/phyelds/phyelds/issues/79)) ([ba00371](https://github.com/phyelds/phyelds/commit/ba003715ff03b0b0034be480dc37e9660b304837)), closes [#61](https://github.com/phyelds/phyelds/issues/61) [#61](https://github.com/phyelds/phyelds/issues/61) [#61](https://github.com/phyelds/phyelds/issues/61) [#61](https://github.com/phyelds/phyelds/issues/61) [#61](https://github.com/phyelds/phyelds/issues/61) [#61](https://github.com/phyelds/phyelds/issues/61) [#68](https://github.com/phyelds/phyelds/issues/68) [#75](https://github.com/phyelds/phyelds/issues/75) [#76](https://github.com/phyelds/phyelds/issues/76)
* **vm:** run synchronous and asynchronous rounds of many devices ([#66](https://github.com/phyelds/phyelds/issues/66)) ([e76de83](https://github.com/phyelds/phyelds/commit/e76de83cf736130ef2967df22a99c6b6720626b2)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)

### Performance improvements

* **simulator:** find the neighbors within a radius through a uniform grid ([#67](https://github.com/phyelds/phyelds/issues/67)) ([232b149](https://github.com/phyelds/phyelds/commit/232b1497b04b96238b9807f0fa73c0fabfe0efc8)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)

### Build and continuous integration

* auto-merge major dependabot updates too ([#73](https://github.com/phyelds/phyelds/issues/73)) ([47ea56c](https://github.com/phyelds/phyelds/commit/47ea56c758c768150c06efe67b2931ec5dd00088))
* **deps-dev:** bump the npm group across 1 directory with 2 updates ([#70](https://github.com/phyelds/phyelds/issues/70)) ([98c8a1e](https://github.com/phyelds/phyelds/commit/98c8a1e7fcc7df6e9d67f847624343f4bc623e40))
* **deps-dev:** bump virtualenv from 21.14.11 to 21.14.13 ([#27](https://github.com/phyelds/phyelds/issues/27)) ([feed209](https://github.com/phyelds/phyelds/commit/feed209fdb08bc5045b086fb0acaa4984dab4087))
* **deps:** bump the actions group across 1 directory with 8 updates ([#19](https://github.com/phyelds/phyelds/issues/19)) ([fc403e8](https://github.com/phyelds/phyelds/commit/fc403e8ec4ddfd114d93d45aa34b142cabe89610))
* merge dependabot updates automatically once the checks pass ([#72](https://github.com/phyelds/phyelds/issues/72)) ([8552a8a](https://github.com/phyelds/phyelds/commit/8552a8a26513b9d0d04259907f06dcb6cd4b75b5))
* use the release token for checkout credentials ([#80](https://github.com/phyelds/phyelds/issues/80)) ([3d5c7b0](https://github.com/phyelds/phyelds/commit/3d5c7b05d123a947a4cd60b6324ad93ecc9350db))

### Style improvements

* clean up useless comments ([#71](https://github.com/phyelds/phyelds/issues/71)) ([12594c5](https://github.com/phyelds/phyelds/commit/12594c57d120956f1386863ff28e3aeae252f887))

## [9.5.2](https://github.com/phyelds/phyelds/compare/9.5.1...9.5.2) (2026-11-03)

### Bug Fixes

* **calculus:** mangle the private names of aggregate methods as python does ([#69](https://github.com/phyelds/phyelds/issues/69)) ([4fa5cb3](https://github.com/phyelds/phyelds/commit/4fa5cb3e2edaebc12e9ada31c16c8196d2aeb59c))

## [9.5.1](https://github.com/phyelds/phyelds/compare/9.5.0...9.5.1) (2026-11-02)

### Performance improvements

* **calculus:** rewrite each aggregate function once, not at each call ([#64](https://github.com/phyelds/phyelds/issues/64)) ([bae80ab](https://github.com/phyelds/phyelds/commit/bae80aba2077ee35c57fe50a5a6a19897a975258)), closes [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37) [#37](https://github.com/phyelds/phyelds/issues/37)

## [9.5.0](https://github.com/phyelds/phyelds/compare/9.4.2...9.5.0) (2026-11-02)

### Features

* support python 3.14 ([#65](https://github.com/phyelds/phyelds/issues/65)) ([09941da](https://github.com/phyelds/phyelds/commit/09941dab64ec9130d04797ad2e5166f1e7b4a002))

## [9.4.2](https://github.com/phyelds/phyelds/compare/9.4.1...9.4.2) (2026-11-01)

### Documentation

* **integration:** show the baseline of the benchmarks on a page ([#62](https://github.com/phyelds/phyelds/issues/62)) ([52b71bf](https://github.com/phyelds/phyelds/commit/52b71bfc29f077d9683482a2ea091f81c16aa889)), closes [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36)

### General maintenance

* **pre-commit:** lint the paths that ci lints, not the staged files ([#63](https://github.com/phyelds/phyelds/issues/63)) ([e2834d7](https://github.com/phyelds/phyelds/commit/e2834d76dcc31d57d448a641fc143c27a05e388e))
* **release:** 9.4.2 [skip ci] ([38a5658](https://github.com/phyelds/phyelds/commit/38a565855abd37f915dba50dae50e1dc85ba39c1)), closes [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36)

## [9.4.2](https://github.com/phyelds/phyelds/compare/9.4.1...9.4.2) (2026-11-01)

### Documentation

* **integration:** show the baseline of the benchmarks on a page ([#62](https://github.com/phyelds/phyelds/issues/62)) ([52b71bf](https://github.com/phyelds/phyelds/commit/52b71bfc29f077d9683482a2ea091f81c16aa889)), closes [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36)

## [9.4.1](https://github.com/phyelds/phyelds/compare/9.4.0...9.4.1) (2026-11-01)

### Documentation

* **integration:** state the round semantics of each host ([#58](https://github.com/phyelds/phyelds/issues/58)) ([b1cf236](https://github.com/phyelds/phyelds/commit/b1cf23639f95d84904ecf172783f07e0b79a1f73)), closes [#35](https://github.com/phyelds/phyelds/issues/35) [#35](https://github.com/phyelds/phyelds/issues/35) [#35](https://github.com/phyelds/phyelds/issues/35) [#35](https://github.com/phyelds/phyelds/issues/35)

### General maintenance

* **benchmarks:** measure hosts, adapters and phyelds with many agents ([#59](https://github.com/phyelds/phyelds/issues/59)) ([7fe72db](https://github.com/phyelds/phyelds/commit/7fe72db500b1276781de8594ed76d27bca21ae81)), closes [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36) [#36](https://github.com/phyelds/phyelds/issues/36)

## [9.4.0](https://github.com/phyelds/phyelds/compare/9.3.1...9.4.0) (2026-11-01)

### Features

* **vm:** snapshot and restore the state and messages of a device ([#60](https://github.com/phyelds/phyelds/issues/60)) ([fa0294c](https://github.com/phyelds/phyelds/commit/fa0294c0be4aabee8989528484b05c990159accd)), closes [#38](https://github.com/phyelds/phyelds/issues/38) [#38](https://github.com/phyelds/phyelds/issues/38)

## [9.3.1](https://github.com/phyelds/phyelds/compare/9.3.0...9.3.1) (2026-10-31)

### Bug Fixes

* **release:** require the core of their own release in all packages ([#57](https://github.com/phyelds/phyelds/issues/57)) ([38b5b28](https://github.com/phyelds/phyelds/commit/38b5b28097ac78b26d86f358b31934c7f3eeb02a)), closes [#56](https://github.com/phyelds/phyelds/issues/56)

## [9.3.0](https://github.com/phyelds/phyelds/compare/9.2.0...9.3.0) (2026-10-30)

### Features

* **codec:** add a compact binary wire format ([#55](https://github.com/phyelds/phyelds/issues/55)) ([0ec5049](https://github.com/phyelds/phyelds/commit/0ec5049549cb76954be2793fa10405753258e677)), closes [#47](https://github.com/phyelds/phyelds/issues/47) [#47](https://github.com/phyelds/phyelds/issues/47) [#47](https://github.com/phyelds/phyelds/issues/47) [#47](https://github.com/phyelds/phyelds/issues/47) [#47](https://github.com/phyelds/phyelds/issues/47) [#47](https://github.com/phyelds/phyelds/issues/47) [#47](https://github.com/phyelds/phyelds/issues/47)

### Bug Fixes

* **processes:** enter the key of a process through the path encoding ([#54](https://github.com/phyelds/phyelds/issues/54)) ([3709159](https://github.com/phyelds/phyelds/commit/3709159bd919467ba814bd50cfc5c84703e5effc))

## [9.2.0](https://github.com/phyelds/phyelds/compare/9.1.0...9.2.0) (2026-10-30)

### Features

* **vm:** send each neighbor its own value of a field ([#53](https://github.com/phyelds/phyelds/issues/53)) ([a725cd4](https://github.com/phyelds/phyelds/commit/a725cd477260dad3dd5658f40a08479df28d68bc))

## [9.1.0](https://github.com/phyelds/phyelds/compare/9.0.0...9.1.0) (2026-10-30)

### Features

* **micropython:** smaller builds for small targets ([#49](https://github.com/phyelds/phyelds/issues/49)) ([c60532f](https://github.com/phyelds/phyelds/commit/c60532ffc3d74a46617796e09cd09a1c3af9442c)), closes [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48) [#48](https://github.com/phyelds/phyelds/issues/48)

## [9.0.0](https://github.com/phyelds/phyelds/compare/8.13.1...9.0.0) (2026-10-30)

### ⚠ BREAKING CHANGES

* **vm:** compact keys are hashed otherwise, in small integers: devices in compact mode must all run this version or later.

### Features

* **vm:** encode alignment paths as the program enters them ([#51](https://github.com/phyelds/phyelds/issues/51)) ([d12c24a](https://github.com/phyelds/phyelds/commit/d12c24a739af5fa929d85fe4e5360ddf60e7c64b)), closes [#50](https://github.com/phyelds/phyelds/issues/50) [#50](https://github.com/phyelds/phyelds/issues/50) [#50](https://github.com/phyelds/phyelds/issues/50) [#50](https://github.com/phyelds/phyelds/issues/50) [#50](https://github.com/phyelds/phyelds/issues/50)

## [8.13.1](https://github.com/phyelds/phyelds/compare/8.13.0...8.13.1) (2026-10-26)

### Bug Fixes

* **argos:** remove time, which local_time already reads ([#46](https://github.com/phyelds/phyelds/issues/46)) ([8ff9609](https://github.com/phyelds/phyelds/commit/8ff9609fe834466df4dd53bcf102e391c082821c)), closes [#34](https://github.com/phyelds/phyelds/issues/34) [#34](https://github.com/phyelds/phyelds/issues/34) [#34](https://github.com/phyelds/phyelds/issues/34)

## [8.13.0](https://github.com/phyelds/phyelds/compare/8.12.0...8.13.0) (2026-10-26)

### Features

* **webots:** run and test the controller on every wheeled robot of webots ([#45](https://github.com/phyelds/phyelds/issues/45)) ([3b9c3bd](https://github.com/phyelds/phyelds/commit/3b9c3bd0f110a903494be4545111914b6363f33b))

## [8.12.0](https://github.com/phyelds/phyelds/compare/8.11.1...8.12.0) (2026-10-26)

### Features

* **webots:** one controller for any robot, with the sensors and actuators of argos ([#44](https://github.com/phyelds/phyelds/issues/44)) ([0cb6876](https://github.com/phyelds/phyelds/commit/0cb6876b03831763aa2b7cee43e1d7c141efef4c)), closes [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33) [#33](https://github.com/phyelds/phyelds/issues/33)

## [8.11.1](https://github.com/phyelds/phyelds/compare/8.11.0...8.11.1) (2026-10-26)

### Documentation

* ask to check and close related issues ([0679623](https://github.com/phyelds/phyelds/commit/06796236684026cff908adb535905eb0b8483e58))
* drop the body from commit messages ([128e7d8](https://github.com/phyelds/phyelds/commit/128e7d853621f52917f0b1f8bb4b5c5df1eed13d))

## [8.11.0](https://github.com/phyelds/phyelds/compare/8.10.0...8.11.0) (2026-10-25)

### Features

* **vmas:** share typed sensors and actions with programs ([ef264e7](https://github.com/phyelds/phyelds/commit/ef264e70a2195b2bbf1eab03f5c344b8e7922b62))

### Bug Fixes

* **vmas:** keep sensor types stable and select environment zero ([b19e58a](https://github.com/phyelds/phyelds/commit/b19e58ab552d1e7df82e9388b201706f913b2a51))
* **vmas:** name the node when an action is missing ([6c40762](https://github.com/phyelds/phyelds/commit/6c407626feab4bfa920bdca0725e28b0052d1419))

### Refactoring

* **vmas:** document and annotate the sensor adapter ([518e618](https://github.com/phyelds/phyelds/commit/518e61802cca03709a260e8e75ad5b9461c03f09))

## [8.10.0](https://github.com/phyelds/phyelds/compare/8.9.1...8.10.0) (2026-10-25)

### Features

* **argos:** name the sensors and actuators of the robots once ([#31](https://github.com/phyelds/phyelds/issues/31)) ([f686fa2](https://github.com/phyelds/phyelds/commit/f686fa2146842950f59295be5c44a76747558e5e))

## [8.9.1](https://github.com/phyelds/phyelds/compare/8.9.0...8.9.1) (2026-10-25)

### Bug Fixes

* **argos:** reconfigure a build directory made from other sources ([#30](https://github.com/phyelds/phyelds/issues/30)) ([74867c3](https://github.com/phyelds/phyelds/commit/74867c353e973819ebef444fa942be79419bbd60))

## [8.9.0](https://github.com/phyelds/phyelds/compare/8.8.7...8.9.0) (2026-10-25)

### Features

* run phyelds programs on any ARGoS robot ([#29](https://github.com/phyelds/phyelds/issues/29)) ([6d5e8dc](https://github.com/phyelds/phyelds/commit/6d5e8dcd3b82524ef264df2c266df93b2dc4c625))

## [8.8.7](https://github.com/phyelds/phyelds/compare/8.8.6...8.8.7) (2026-10-25)

### Documentation

* space the buttons of the home page when they wrap ([133cf04](https://github.com/phyelds/phyelds/commit/133cf042a3bd7813957c4f31f55955d174a36081))

## [8.8.6](https://github.com/phyelds/phyelds/compare/8.8.5...8.8.6) (2026-10-25)

### Documentation

* only the p in the logo square, and whole nodes in the wordmark ([010af14](https://github.com/phyelds/phyelds/commit/010af14190a47b9b6b5c8e9bb6e1ead006e791bb))

## [8.8.5](https://github.com/phyelds/phyelds/compare/8.8.4...8.8.5) (2026-10-25)

### Documentation

* the logo square and the name again in the header ([785dfd5](https://github.com/phyelds/phyelds/commit/785dfd514d9031bf6d3352d05c158c85ba5a37e9))

## [8.8.4](https://github.com/phyelds/phyelds/compare/8.8.3...8.8.4) (2026-10-25)

### Documentation

* a larger p in the wordmark ([24dc87c](https://github.com/phyelds/phyelds/commit/24dc87ce9ac8f984a0144bb8bab32892935b4548))

## [8.8.3](https://github.com/phyelds/phyelds/compare/8.8.2...8.8.3) (2026-10-25)

### Documentation

* show the wordmark in the header of the site ([7ac1b73](https://github.com/phyelds/phyelds/commit/7ac1b7317a975400254bdf4b8298eca539118b9a))

### Revert previous changes

* restore the original p of the logo ([2300c6f](https://github.com/phyelds/phyelds/commit/2300c6f844ffc67be279df226761ab8897b8de3d))

## [8.8.2](https://github.com/phyelds/phyelds/compare/8.8.1...8.8.2) (2026-10-25)

### Documentation

* a simpler, bolder p for the logo at small sizes ([886e0fe](https://github.com/phyelds/phyelds/commit/886e0fe609b3e57ead0ac04c74c128493db33ef2))

## [8.8.1](https://github.com/phyelds/phyelds/compare/8.8.0...8.8.1) (2026-10-25)

### Documentation

* use the svg logos and a wordmark with the network p ([435fe5f](https://github.com/phyelds/phyelds/commit/435fe5f2fceb2db523b3faa8f8891d6e1ce53829))

## [8.8.0](https://github.com/phyelds/phyelds/compare/8.7.0...8.8.0) (2026-10-20)

### Features

* **playground:** show the program, the network, or both ([#26](https://github.com/phyelds/phyelds/issues/26)) ([c7b2c35](https://github.com/phyelds/phyelds/commit/c7b2c35501eb3d9372cfe7395cf71b5c66cdffc5))

## [8.7.0](https://github.com/phyelds/phyelds/compare/8.6.0...8.7.0) (2026-10-20)

### Features

* **playground:** grouped, searchable examples and swarms that move ([#25](https://github.com/phyelds/phyelds/issues/25)) ([c0c1cd3](https://github.com/phyelds/phyelds/commit/c0c1cd3132f03ca182ccb88c5b9db338f7842510)), closes [#24](https://github.com/phyelds/phyelds/issues/24)

## [8.6.0](https://github.com/phyelds/phyelds/compare/8.5.0...8.6.0) (2026-10-20)

### Features

* **libraries:** typed sensors and actuators ([#23](https://github.com/phyelds/phyelds/issues/23)) ([4296e0a](https://github.com/phyelds/phyelds/commit/4296e0abca51fad9b971e9b004de0ca33f90154e))

## [8.5.0](https://github.com/phyelds/phyelds/compare/8.4.2...8.5.0) (2026-10-20)

### Features

* **experimental:** swarm movement and formations ([#21](https://github.com/phyelds/phyelds/issues/21)) ([324deea](https://github.com/phyelds/phyelds/commit/324deea0eed7af66cd2776c4cce9309a3494fa3a))

## [8.4.2](https://github.com/phyelds/phyelds/compare/8.4.1...8.4.2) (2026-10-20)

### Documentation

* improve explanation, better rendering for docs ([d105cd8](https://github.com/phyelds/phyelds/commit/d105cd8965f1f0107cfbdd2b250fb2ac865059a1))

## [8.4.1](https://github.com/phyelds/phyelds/compare/8.4.0...8.4.1) (2026-10-20)

### Documentation

* better visual for wlakthrough ([a08a52f](https://github.com/phyelds/phyelds/commit/a08a52fb6d8803d191cb364c05e9e68f7008314d))

## [8.4.0](https://github.com/phyelds/phyelds/compare/8.3.0...8.4.0) (2026-10-19)

### Features

* **simulator:** neighborhoods whose ranges adapt to the crowd ([#22](https://github.com/phyelds/phyelds/issues/22)) ([2e0ea04](https://github.com/phyelds/phyelds/commit/2e0ea046ce353b53b5315a82b76bdfdf8abc121b))

### Build and continuous integration

* **deps-dev:** bump handlebars from 4.7.8 to 4.7.10 ([#17](https://github.com/phyelds/phyelds/issues/17)) ([23d7b4b](https://github.com/phyelds/phyelds/commit/23d7b4be51be6bc66fe09f9a264022d5b748b199))
* fix the dependabot alerts and let dependabot check weekly ([#16](https://github.com/phyelds/phyelds/issues/16)) ([bd42ce0](https://github.com/phyelds/phyelds/commit/bd42ce0ebfca326c011365a86568542237a1c9c0))

## [8.3.0](https://github.com/phyelds/phyelds/compare/8.2.0...8.3.0) (2026-10-19)

### Features

* **experimental:** collective state machines ([#15](https://github.com/phyelds/phyelds/issues/15)) ([a501bc1](https://github.com/phyelds/phyelds/commit/a501bc182f6257b19c8b534915df78cf48ce07a1))

## [8.2.0](https://github.com/phyelds/phyelds/compare/8.1.0...8.2.0) (2026-10-19)

### Features

* run phyelds programs on Webots robots ([#14](https://github.com/phyelds/phyelds/issues/14)) ([dc0dffe](https://github.com/phyelds/phyelds/commit/dc0dffec72ce9d9cb5f1e81a8a378d192e3a5ce3))

## [8.1.0](https://github.com/phyelds/phyelds/compare/8.0.0...8.1.0) (2026-10-19)

### Features

* **mesa:** run phyelds programs on the agents of a Mesa model ([#13](https://github.com/phyelds/phyelds/issues/13)) ([39f031e](https://github.com/phyelds/phyelds/commit/39f031e9ac1c41da59a00389e01bf534b52c3c64))

## [8.0.0](https://github.com/phyelds/phyelds/compare/7.7.0...8.0.0) (2026-10-19)

### ⚠ BREAKING CHANGES

* `pip install phyelds` no longer installs the
simulator. Install `phyelds-simulator` (or
`phyelds-simulator[jupyter]`, which replaces `phyelds[jupyter]`); it
brings a compatible phyelds, and `phyelds.simulator` imports as before.

* ci: lint, build and release phyelds-simulator with the core

The simulator is linted and its distribution built in CI, as when it
was part of src. semantic-release gives it the version of the core,
writes its changelog, and publishes it after the core and before
phyelds-vmas, which depends on it.

* docs: install the simulator from phyelds-simulator

The installation instructions point to phyelds-simulator, which brings
phyelds with it, for whoever wants to simulate, and to phyelds alone
for the core; the jupyter extra is now the simulator's. The simulator
is no longer called bundled, and CLAUDE.md describes the new layout and
the lint command of CI.

* refactor(micropython): drop what the simulator split left unused

The MicroPython build excluded the simulator from the copy of
phyelds, and redirected pkgutil to a stand-in: the core no longer has
a simulator, and declares its namespace with __import__("pkgutil") in a
try block, which needs no stand-in. Both go. The check that the core
does not load the simulator's dependencies now covers the codec too.

* test: cover the phyelds namespace, with and without pkgutil

The package extends its path to the simulator and the other packages
of the namespace, and stays a plain package where pkgutil is missing,
as on MicroPython: that branch was never run on CPython.

* ci: measure coverage by folder, the simulator included

Coverage of the phyelds package does not follow the namespace into
packages/phyelds-simulator for modules that no test imports, so the
simulator's actions and exporter dropped out of the report instead of
counting as uncovered. Coverage is now measured on the source folders
of the core and of the simulator.

### Features

* move the simulator to the phyelds-simulator package ([#12](https://github.com/phyelds/phyelds/issues/12)) ([53cae73](https://github.com/phyelds/phyelds/commit/53cae73655ba511e0bd512229b30ea5d8255d63f))

## [7.7.0](https://github.com/phyelds/phyelds/compare/7.6.6...7.7.0) (2026-10-19)

### Features

* support MicroPython on ESP32 ([#11](https://github.com/phyelds/phyelds/issues/11)) ([2a153e7](https://github.com/phyelds/phyelds/commit/2a153e77d778f71012baab46a0906f098804e968))

## [7.6.6](https://github.com/phyelds/phyelds/compare/7.6.5...7.6.6) (2026-10-18)

### Documentation

* **readme:** build the channel from the distances to its two ends ([7a7d931](https://github.com/phyelds/phyelds/commit/7a7d931d94675cc56a09ec6891425ce21788f941))

## [7.6.5](https://github.com/phyelds/phyelds/compare/7.6.4...7.6.5) (2026-10-18)

### Documentation

* **readme:** point to the documentation instead of repeating it ([8d53f49](https://github.com/phyelds/phyelds/commit/8d53f494ad567bc0203531aeaaa36356dd40342b))
* **readme:** show a channel as the first example ([e040df4](https://github.com/phyelds/phyelds/commit/e040df47c91afe57cd8a7be476f14efca3c12a5a))

### Build and continuous integration

* authenticate the coverage upload with oidc ([e322c7f](https://github.com/phyelds/phyelds/commit/e322c7feb6174d5d4005c3d2add73ab8156c4b98))
* report the test coverage to codecov ([058edb9](https://github.com/phyelds/phyelds/commit/058edb997da3585ed5e7d95f50174f42a0df9250))

## [7.6.4](https://github.com/phyelds/phyelds/compare/7.6.3...7.6.4) (2026-10-18)

### Documentation

* center the animations in the column of the pages ([5bde77b](https://github.com/phyelds/phyelds/commit/5bde77b9019bec66b0f24335844533787906fad0))
* draw the animations of the docs in the dark theme too ([a8f6acd](https://github.com/phyelds/phyelds/commit/a8f6acd1caa4777a89ccf95a69bc52c387452d33))
* draw the figures of the docs in the dark theme too ([44c6169](https://github.com/phyelds/phyelds/commit/44c6169bb8b25362e14d7bbc7671ed03507d7a9b))
* **examples:** draw the figures of the docs at the width of the column ([bae22a8](https://github.com/phyelds/phyelds/commit/bae22a8b6eed417f69916ece30772124878efe69))
* **examples:** regenerate the animations of the library pages ([aa8b57d](https://github.com/phyelds/phyelds/commit/aa8b57d3ce01fbf077e6363332a9140f089ce70a))
* **home:** let the animation of the hero sit on the page, unframed ([ed48821](https://github.com/phyelds/phyelds/commit/ed4882101925522c79e4a5e56b9101c3b7db0a08))
* **home:** show the playground in 3D at the top of the home page ([61e4e9c](https://github.com/phyelds/phyelds/commit/61e4e9c315b33766f64a1e9367f7f3dc3d5cb6c5))

### Build and continuous integration

* add puppeteer-core to record the playground ([20a619c](https://github.com/phyelds/phyelds/commit/20a619c1fa8c8ebe4e3855bd9db90ca4bf0a4dcd))

## [7.6.3](https://github.com/phyelds/phyelds/compare/7.6.2...7.6.3) (2026-10-18)

### Bug Fixes

* **calculus:** report errors of aggregate functions at their own line ([c56b2d6](https://github.com/phyelds/phyelds/commit/c56b2d6d7694606da9b5dec57a4cffc63b1637d2))

### Documentation

* **alignment:** show the paths that the branches really get ([907471c](https://github.com/phyelds/phyelds/commit/907471c907f89d0651c95257af43489abc3f7503))
* describe the live playground where the docs point to it ([ecaac7d](https://github.com/phyelds/phyelds/commit/ecaac7df4ae004afc9256185afaef1b941be604a))
* **examples:** build the channel of the playground from its distances ([f707d64](https://github.com/phyelds/phyelds/commit/f707d6499323550463690c20b697c00b32363106))
* **examples:** turn the playground examples into programs ([5962f33](https://github.com/phyelds/phyelds/commit/5962f33c2a485bc25af72c2006817bac63cac220))
* **home:** turn the home page into a landing page ([7d0c208](https://github.com/phyelds/phyelds/commit/7d0c20865fade6666fae0a7b3830e39440d70098))
* **integration:** fix the setup call and the phases of a round ([22e717a](https://github.com/phyelds/phyelds/commit/22e717a8b0822c1cff9a4a6e0f57605ff4075cda))
* **playground:** choose the colours and the height of each layer ([796d869](https://github.com/phyelds/phyelds/commit/796d8693fcfd4278d879fefcda8f321b601fa61c))
* **playground:** choose the size, the radius and the speed of the network ([47c2084](https://github.com/phyelds/phyelds/commit/47c2084b7ebb1c5587dc4baa3ad33570c51c8dd5))
* **playground:** complete the names of the code with jedi ([0c4d064](https://github.com/phyelds/phyelds/commit/0c4d0645c37644558caf01b920afb7bb5722b47d))
* **playground:** drop the pillars of the devices from a stack of layers ([92a9e06](https://github.com/phyelds/phyelds/commit/92a9e06304d49af2e31ace8d987fb2b366c6e1ca))
* **playground:** drop the stems under the devices of a single layer too ([1983e6e](https://github.com/phyelds/phyelds/commit/1983e6e00284877d38fecffb8be85987a586cdfe))
* **playground:** hide layers, or show them one at a time ([d617bf2](https://github.com/phyelds/phyelds/commit/d617bf2677879cbc3f38c366222cea285a6bb75c))
* **playground:** keep the hint of the stage clear of the rounds ([bd75517](https://github.com/phyelds/phyelds/commit/bd755175d19d69d18a0f6a357f0f42dce5aa48a3))
* **playground:** keep the list of the layers readable on a phone ([d2edb3c](https://github.com/phyelds/phyelds/commit/d2edb3cbe46568f81deff4642fa337c960522dca))
* **playground:** keep the result on top and let the watches move ([dd409a3](https://github.com/phyelds/phyelds/commit/dd409a363845048084f9abc5270ef4dce0779302))
* **playground:** look at a layer from above, in 2D ([b422c4a](https://github.com/phyelds/phyelds/commit/b422c4a96e9f82025527c713b76d863dd45c7ed2))
* **playground:** move the devices and change how many there are ([03861e8](https://github.com/phyelds/phyelds/commit/03861e839ebec56db610817cafe7cadfa6267e75))
* **playground:** move the layer in front with Shift and the arrows ([05e67df](https://github.com/phyelds/phyelds/commit/05e67dfbf38e183c9104a3247fb2e3f3977771c8))
* **playground:** offer the names that complete the code as it is typed ([16f4982](https://github.com/phyelds/phyelds/commit/16f49823025eb49f1194a79b1ee77bbebb100e9f))
* **playground:** report errors and keep the network going ([360325d](https://github.com/phyelds/phyelds/commit/360325d667a804173b825d677d53a017fb16632e))
* **playground:** run the program live on a network in 3D ([47127d2](https://github.com/phyelds/phyelds/commit/47127d283865ac30b1e16f9fce7666521e0cb1e3))
* **playground:** run the program on the network of the page ([68b495e](https://github.com/phyelds/phyelds/commit/68b495e7263c6df9d03d033b10c7d480f46e3cb4))
* **playground:** say that the network stopped after Stop ([809c525](https://github.com/phyelds/phyelds/commit/809c5257023efb106f0abbb3f724f06b6d42dfff))
* **playground:** share the watches along with the program ([c3ff3e9](https://github.com/phyelds/phyelds/commit/c3ff3e9fde9ef7eeb145ad73ee70b903c8a5a4b6))
* **playground:** swap the watches without restarting the devices ([649a976](https://github.com/phyelds/phyelds/commit/649a976af799a3c0c20febe40d5dd122f05ec7f4))
* **playground:** tell when the network is stable ([1b40117](https://github.com/phyelds/phyelds/commit/1b40117074f71bf6e58fc051ecb9bdb3a8ded185))
* **playground:** watch expressions as layers stacked over the result ([f5bc9b4](https://github.com/phyelds/phyelds/commit/f5bc9b43fa67bfec23297d226c6f8ebc637d331d))
* **playground:** watch the expression under a selection ([743563d](https://github.com/phyelds/phyelds/commit/743563d762ab290e13b544508928701891ed92db))
* point to what a page uses before defining it ([e518626](https://github.com/phyelds/phyelds/commit/e5186267896d94e89eca27281bf2603b33a0b42b))
* **reference:** parse both docstring styles and hide private names ([4d8827d](https://github.com/phyelds/phyelds/commit/4d8827df621a9bb7f1c79b75321f62cd98a41741))
* **style:** give the site a lighter, modern look ([b37e41d](https://github.com/phyelds/phyelds/commit/b37e41d3a85577cc42d4f5b11a119649c3864fe0))
* tell the corridor of the tutorial from the library channel ([6f74383](https://github.com/phyelds/phyelds/commit/6f7438336b349a97b0c29b4bccc41597fb4b224c))
* **tutorial:** match the overview with the numbered steps ([83a35d8](https://github.com/phyelds/phyelds/commit/83a35d86ea9717380eb9a6426669ba21060a8b79))
* **walkthrough:** draw stacked layers in the 3D scene ([6b771b2](https://github.com/phyelds/phyelds/commit/6b771b280b5956483f4b7c272aaffe8982bac5bd))
* **walkthrough:** keep the walkthrough out of previous and next ([999e88d](https://github.com/phyelds/phyelds/commit/999e88d11704e9c2d15101a88cee213d07e3ebeb))
* write the maths symbols as plain text ([b24e669](https://github.com/phyelds/phyelds/commit/b24e66919a2ca6a7334e8277df5ce4785c8dfd65))

### Build and continuous integration

* add jedi to the dev dependencies ([9d8eec9](https://github.com/phyelds/phyelds/commit/9d8eec9607d2ff35bee308b213ad2b328ec4ab7c))

### Refactoring

* **walkthrough:** let createNetwork take the places of the devices ([c3e8efa](https://github.com/phyelds/phyelds/commit/c3e8efa1b87d6352728e37ddaa219d95f25922e5))
* **walkthrough:** move the colour scheme script to theme.js ([569930b](https://github.com/phyelds/phyelds/commit/569930b3f530d4772986f4753d5c89713d31cd26))
* **walkthrough:** move the pointer gestures to pointer.js ([dc30784](https://github.com/phyelds/phyelds/commit/dc307843e6885d3686b6e06906d98beea93e1ce0))

## [7.6.2](https://github.com/phyelds/phyelds/compare/7.6.1...7.6.2) (2026-10-16)

### Documentation

* **walkthrough:** add interactive 3D step-by-step field and channel explorer ([87d019a](https://github.com/phyelds/phyelds/commit/87d019aa4045f75e1f5016293c0c483de8c5df53))
* **walkthrough:** keep a few neighbors per device as devices are added ([98d7a03](https://github.com/phyelds/phyelds/commit/98d7a03052956f40f013749b80e7bcb956c53aee))
* **walkthrough:** redesign the walkthrough around one field at a time ([d24383b](https://github.com/phyelds/phyelds/commit/d24383bada1f4a6c780939cb6c9e2f38a21dd93a))
* **walkthrough:** turn 3D walkthrough into a full-viewport standalone page ([d028942](https://github.com/phyelds/phyelds/commit/d028942b1a1bd2d73600788b00bff13f48f4fd89))

### Tests

* **examples:** check that the walkthrough references existing files ([ffcba48](https://github.com/phyelds/phyelds/commit/ffcba4814034dbd6eefd090dd5b3a512ba2dde34))

### Refactoring

* **docs:** publish only the walkthrough page from the hook ([78549f2](https://github.com/phyelds/phyelds/commit/78549f254765073a59276d608de439a3de90ada1))

## [7.6.1](https://github.com/phyelds/phyelds/compare/7.6.0...7.6.1) (2026-10-16)

### Documentation

* **assets:** improve remember state evolution diagram across rounds ([c309263](https://github.com/phyelds/phyelds/commit/c3092634423530db785f8bcb2099ffad79c868b5))
* **assets:** replace inline SVGs with matplotlib-rendered conceptual figures ([099f5ae](https://github.com/phyelds/phyelds/commit/099f5ae78277f21aa5bc390378fae7ccbd6d9ca4))
* **concepts:** add visual diagrams and progressive intro to aggregate programs ([4b9d5a2](https://github.com/phyelds/phyelds/commit/4b9d5a2367f0b5182f616e9f18b34b14230716db))
* **concepts:** enrich state, neighborhood-field, alignment, and pitfalls with diagrams ([7ab3c48](https://github.com/phyelds/phyelds/commit/7ab3c48d48a68f0ac2f69f6bcc8c4bd0542fd4df))
* **examples:** add leaders and bubbles playground examples and animations ([815cfc3](https://github.com/phyelds/phyelds/commit/815cfc38376cf5b0492bcdebd068cad6212090ce))
* **libraries:** restructure standard libraries into thematic guides and linearize nav ([843334f](https://github.com/phyelds/phyelds/commit/843334f13186f1b4be665d2b5ee25a5f32ab944a))
* **mkdocs:** enable footer navigation, code annotations, and mermaid diagrams ([3caf59f](https://github.com/phyelds/phyelds/commit/3caf59fab597317130eda137070aa5a60bc3e68d))
* replace mermaid blocks with custom theme-aware SVG diagrams and cards ([5f2237d](https://github.com/phyelds/phyelds/commit/5f2237d8a6c6795c60f1559492dca85e5efdd9f7))
* **tutorial:** expand tutorial with diagrams, annotations, and channel composition ([a87c660](https://github.com/phyelds/phyelds/commit/a87c66076e6f2ac3705a71c6a26efd9f439024a5))

## [7.6.0](https://github.com/phyelds/phyelds/compare/7.5.0...7.6.0) (2026-10-16)

### Features

* **libraries:** add multi_path collect strategy and gossip_mean from FCPP ([76d330a](https://github.com/phyelds/phyelds/commit/76d330a8c2c801cf5566d1a83890a11717f160ba))
* **libraries:** add SLCS spatial logic and Past-CTL temporal logic from FCPP ([7fec617](https://github.com/phyelds/phyelds/commit/7fec6176c183ab3209c2f876ae704cba77341adb))

### Documentation

* **libraries:** document spatial/temporal logic, multi_path collect, and gossip_mean ([1657716](https://github.com/phyelds/phyelds/commit/16577165cea8067c1e4cdf4b07abe37b56351cb2))
* **readme:** add project heritage, main contributors, and acknowledgments ([e750522](https://github.com/phyelds/phyelds/commit/e75052294ab0e7a9db09dde4935c5768955b0802))

## [7.5.0](https://github.com/phyelds/phyelds/compare/7.4.0...7.5.0) (2026-10-16)

### Features

* **libraries:** add [@process](https://github.com/process) decorator, guard functions, and bubble context manager ([84595c2](https://github.com/phyelds/phyelds/commit/84595c233b2eb1a8b80cc74207e9243843c2bcd7))
* **libraries:** add distance_between, channel, and summarize blocks from ScaFi ([7734cc2](https://github.com/phyelds/phyelds/commit/7734cc2c2b3024476b8b33eaa0df5f442880d5ff))
* **libraries:** add reactive state and time operators from ScaFi ([5b1d02e](https://github.com/phyelds/phyelds/commit/5b1d02e27c13c905712ba6fe954895b5cce9aad2))
* **libraries:** add ScaFi-style aggregate processes (spawn) with lifecycle management ([dd3068f](https://github.com/phyelds/phyelds/commit/dd3068f92771f4ce353dbbd8cf2c4d7c3b724068))

### Documentation

* **libraries:** document aggregate processes, channel, summarize, and reactive operators ([ea0f976](https://github.com/phyelds/phyelds/commit/ea0f97655c3e641c2a1ad4d542730739f84cc310))

## [7.4.0](https://github.com/phyelds/phyelds/compare/7.3.0...7.4.0) (2026-10-16)

### Features

* **data:** add collapse and transformation methods to NeighborhoodField ([c710812](https://github.com/phyelds/phyelds/commit/c7108126fd90f56ab1950f41c55efadafcbc8909))
* **libraries:** add delta_time, shared_clock, timer, and time_replicated ([398182b](https://github.com/phyelds/phyelds/commit/398182b0cdcb781f8297efe3ccc860a4d0216fbd))
* **libraries:** add PathValue, non_looping_paths, and path_coherence utilities ([9b6fe81](https://github.com/phyelds/phyelds/commit/9b6fe81b2b576c5d8ca43f72557b171ccc1fe7f3))
* **libraries:** add pluggable gossip strategies, key selector, and any_node ([09f5224](https://github.com/phyelds/phyelds/commit/09f52244959b89a6f87ab95d592102419f518499))
* **libraries:** add pluggable leader election with loop-free candidacy and finite area check ([2c1302f](https://github.com/phyelds/phyelds/commit/2c1302fc8d875e15e7ba7340510e22970dc03236))
* **libraries:** add pluggable spreading strategies and path_coherent gradient ([c9a0394](https://github.com/phyelds/phyelds/commit/c9a0394dff4b7816a261a47923e5b1af1045d72f))
* **libraries:** add point_to_point collect strategy, mean_values, and find_parents ([07525b4](https://github.com/phyelds/phyelds/commit/07525b4d755733135e0cb49ded842fc134b69089))
* **libraries:** support n-dimensional and custom positions in neighbors_distances ([ea821ae](https://github.com/phyelds/phyelds/commit/ea821aeaa83159e39a6f06c48292d292ed0a0694))

### Bug Fixes

* **libraries:** track replica spawn_time in time_replicated to prevent multi-hop timer drift ([5ba9bcc](https://github.com/phyelds/phyelds/commit/5ba9bcc35e6d6a2e546d3e1a0146d749b51f70f2))

### Documentation

* **libraries:** document pluggable strategies and NeighborhoodField collapse methods ([479867f](https://github.com/phyelds/phyelds/commit/479867fdcf6e276c7acc7cd7b5439d4852cce6f8))

## [7.3.0](https://github.com/phyelds/phyelds/compare/7.2.0...7.3.0) (2026-10-16)

### Features

* **calculus:** add exchange operator for anisotropic state and messaging ([5aa200b](https://github.com/phyelds/phyelds/commit/5aa200b92aa7f91f71904f86b14dc79fb081d406))
* **data:** add default value and per-node lookup to NeighborhoodField ([e47fdd1](https://github.com/phyelds/phyelds/commit/e47fdd1eb98665d2934b4e9efeee6022b1270ba5))

### Documentation

* **calculus:** document the exchange operator and NeighborhoodField.for_node ([be9c925](https://github.com/phyelds/phyelds/commit/be9c925a41c97f4006566ef48986e42c0c042876))

## [7.2.0](https://github.com/phyelds/phyelds/compare/7.1.8...7.2.0) (2026-10-13)

### Features

* **calculus:** align the branches of conditional expressions ([927e84e](https://github.com/phyelds/phyelds/commit/927e84e1cbce43e8a088170972e99f522be678be))

### Documentation

* describe the alignment of conditional expressions ([ed9fcb5](https://github.com/phyelds/phyelds/commit/ed9fcb518edbfd4ec354095f92d41e59b77f2507))

## [7.1.8](https://github.com/phyelds/phyelds/compare/7.1.7...7.1.8) (2026-10-13)

### Documentation

* highlight the code in the playground editor ([7e3937c](https://github.com/phyelds/phyelds/commit/7e3937c339d29c9d1abc477ff2b0a714319d1c17))

## [7.1.7](https://github.com/phyelds/phyelds/compare/7.1.6...7.1.7) (2026-10-13)

### Bug Fixes

* **simulator:** import IPython lazily in render ([6cc59c3](https://github.com/phyelds/phyelds/commit/6cc59c3009ece80cfa73727baa08b2dfd95e865f))

### Documentation

* add a playground that runs phyelds in the browser ([e959b4c](https://github.com/phyelds/phyelds/commit/e959b4c584722bf7dc0094edcb1b9a738e13a820))
* add the examples of the playground ([9153afe](https://github.com/phyelds/phyelds/commit/9153afeeba8bdae533d366ad984063049e0b2556))
* add the python runner of the browser playground ([73ca075](https://github.com/phyelds/phyelds/commit/73ca075a292ac83ac019429a490521866a926366))
* link the docs to the playground examples ([50184e0](https://github.com/phyelds/phyelds/commit/50184e0d537018989f90c8ff458adc36306a3df0))
* publish phyelds and the examples for the playground ([668af73](https://github.com/phyelds/phyelds/commit/668af7329da94e2ffe7a7ad8be45fb018a6b000e))

### Tests

* bound the playground examples in rounds, not seconds ([8dbfa4f](https://github.com/phyelds/phyelds/commit/8dbfa4fd7dfa60b68916c968370837441151308d))

### Build and continuous integration

* make ipython an optional jupyter extra ([4f09c9a](https://github.com/phyelds/phyelds/commit/4f09c9a4d85fc224cc5f0b657843c0fb9fd1feeb))
* move pre-commit to the dev dependency group ([c858205](https://github.com/phyelds/phyelds/commit/c8582051b23046bf9554d1d7365662e3207d7004))

### Style improvements

* **simulator:** allow pylint to miss the optional IPython ([eeb496e](https://github.com/phyelds/phyelds/commit/eeb496e799b9df7f44f065447653660546d814b3))

## [7.1.6](https://github.com/phyelds/phyelds/compare/7.1.5...7.1.6) (2026-10-13)

### Documentation

* colour the site with the palette of the logo ([f7248d6](https://github.com/phyelds/phyelds/commit/f7248d6b6f5a26597a252a3d97f561d8c5c40b8d))
* draw the gradient animations with the plasma colormap ([4d95bdd](https://github.com/phyelds/phyelds/commit/4d95bdddbd0451ec1a17b5cb2143e2bd27da34c8))

## [7.1.5](https://github.com/phyelds/phyelds/compare/7.1.4...7.1.5) (2026-10-13)

### Documentation

* use the phyelds logo in the documentation site ([e70d3f0](https://github.com/phyelds/phyelds/commit/e70d3f06a0f9d5b18217a6725bcca243ddad21f0))

## [7.1.4](https://github.com/phyelds/phyelds/compare/7.1.3...7.1.4) (2026-10-13)

### Documentation

* improve README and prepare docs site ([#10](https://github.com/phyelds/phyelds/issues/10)) ([79e1607](https://github.com/phyelds/phyelds/commit/79e16070e3de41575fae4553877815ab7bf4938b))

## [7.1.3](https://github.com/phyelds/phyelds/compare/7.1.2...7.1.3) (2026-10-13)

### Documentation

* add CLAUDE.md with tdd, commit and style guidelines ([66e5113](https://github.com/phyelds/phyelds/commit/66e5113811399aec129a38fcb09341c0081910b5))

## [7.1.2](https://github.com/phyelds/phyelds/compare/7.1.1...7.1.2) (2026-10-12)

### Bug Fixes

* do not re-apply decorators stacked above [@aggregate](https://github.com/aggregate) ([#8](https://github.com/phyelds/phyelds/issues/8)) ([3cb43c6](https://github.com/phyelds/phyelds/commit/3cb43c6db338a99d581e79162f6030bca0a7b6a7))
* keep the name and docs of [@aggregate](https://github.com/aggregate) functions ([#9](https://github.com/phyelds/phyelds/issues/9)) ([b1e400a](https://github.com/phyelds/phyelds/commit/b1e400aaac2ccef8affbd417b1d127b0844bd5a8))

## [7.1.1](https://github.com/phyelds/phyelds/compare/7.1.0...7.1.1) (2026-09-03)

### Documentation

* update description to reflect large scale systems ([b05ae1b](https://github.com/phyelds/phyelds/commit/b05ae1b5c12f89a7f0c888484acaeec5b84a0e28))

## [7.1.0](https://github.com/phyelds/phyelds/compare/7.0.0...7.1.0) (2026-08-07)

### Features

* release also vmas ([9bb07ac](https://github.com/phyelds/phyelds/commit/9bb07ac5ef89317e5cbdc0d6ad4ea97c7393a882))

## [7.0.0](https://github.com/phyelds/phyelds/compare/6.0.0...7.0.0) (2026-08-07)

### ⚠ BREAKING CHANGES

* move VMAS as separated packages

### Features

* move VMAS as separated packages ([85d3afd](https://github.com/phyelds/phyelds/commit/85d3afd1bf4dbcaf7bb576868b348640e5c9b5f9))

## [6.0.0](https://github.com/phyelds/phyelds/compare/5.1.0...6.0.0) (2026-04-24)

### ⚠ BREAKING CHANGES

* auto alignment work as expected

### Bug Fixes

* auto alignment work as expected ([261fbcc](https://github.com/phyelds/phyelds/commit/261fbcc38480a81c2ca11d2cf0ccf848b39def76))

## [5.1.0](https://github.com/phyelds/phyelds/compare/5.0.0...5.1.0) (2026-04-24)

### Features

* add ast printing for code transform ([a9452d3](https://github.com/phyelds/phyelds/commit/a9452d3682bf050f8e3cd76972d8fb7af4d02a29))
* prefer str_ instead of print_ ([5d3b73a](https://github.com/phyelds/phyelds/commit/5d3b73ab0fec31093f4b244417b7a2958e0cd2b5))

### Bug Fixes

* adjust tests for print_transformed_code ([0ccc4c4](https://github.com/phyelds/phyelds/commit/0ccc4c4ce4b8fbb226c7d4737778a17ff562654f))
* remove style issue from calculus ([3098c86](https://github.com/phyelds/phyelds/commit/3098c861af9192a916fc3c29d0b0384537049d0e))
* style incosistency in calculus ([38fd60d](https://github.com/phyelds/phyelds/commit/38fd60d00f6ba8d244cac5b09ba91cca09ade73f))

## [5.0.0](https://github.com/phyelds/phyelds/compare/4.3.1...5.0.0) (2026-01-28)

### ⚠ BREAKING CHANGES

* change package structure, abstractions -> vm

### Features

* change package structure, abstractions -> vm ([1728a70](https://github.com/phyelds/phyelds/commit/1728a7056b6e4318b46defb58c1eb38e4910e849))

## [4.3.1](https://github.com/phyelds/phyelds/compare/4.3.0...4.3.1) (2025-12-15)

### Documentation

* describe better the overall idea of phyelds ([5a40a2b](https://github.com/phyelds/phyelds/commit/5a40a2b629d82e93af653276aa1532da02db3167))
* minor on readme flow ([357a131](https://github.com/phyelds/phyelds/commit/357a1313b7a6e9571b5f3e99b41993e605dd3617))

## [4.3.0](https://github.com/phyelds/phyelds/compare/4.2.1...4.3.0) (2025-12-05)

### Features

* let the render work also on jupyter ([cb5b7a8](https://github.com/phyelds/phyelds/commit/cb5b7a88b2f52fba86844ad125261344cc141088))

### Bug Fixes

* remove styling problems ([dae34a1](https://github.com/phyelds/phyelds/commit/dae34a1b8b5b0ab12b9d05cc1370250e67eb92cd))

## [4.2.1](https://github.com/phyelds/phyelds/compare/4.2.0...4.2.1) (2025-12-04)

### Dependency updates

* **core-deps:** reduce the version of ipython for colab ([9f4f451](https://github.com/phyelds/phyelds/commit/9f4f451d62e757974937ad63f18cc2084c8eb16b))

## [4.2.0](https://github.com/phyelds/phyelds/compare/4.1.0...4.2.0) (2025-12-04)

### Features

* support also each event rendering ([2a028da](https://github.com/phyelds/phyelds/commit/2a028da7e53e4392b49d71a5e63c925f92d9ccbf))

## [4.1.0](https://github.com/phyelds/phyelds/compare/4.0.1...4.1.0) (2025-12-04)

### Features

* add support for jupyter rendering ([0ba6a22](https://github.com/phyelds/phyelds/commit/0ba6a221703e548df90899647404d9cf294f853d))

### General maintenance

* update poetry lock ([a8f87b2](https://github.com/phyelds/phyelds/commit/a8f87b27f27a6a998147239c5e0b8f93df750836))
* update poetry lock ([bda5d41](https://github.com/phyelds/phyelds/commit/bda5d41eb0324573fe22cd6aa83de066c949d85e))

## [4.0.1](https://github.com/phyelds/phyelds/compare/4.0.0...4.0.1) (2025-12-04)

### Dependency updates

* **core-deps:** reduce the version for phyelds to 3.12 ([dd00187](https://github.com/phyelds/phyelds/commit/dd00187d64f6da9a217b2630cc3bc67253276a87))

## [4.0.0](https://github.com/phyelds/phyelds/compare/3.2.0...4.0.0) (2025-12-04)

### ⚠ BREAKING CHANGES

* redesing the core abstraction of phyelds (#6)

### Features

* add basic structure for vmas environment ([c6a4729](https://github.com/phyelds/phyelds/commit/c6a4729719f00ab4fe991fcbb7ccfb560e291d2b))
* add decay ([3544efc](https://github.com/phyelds/phyelds/commit/3544efc8e2210ce8691169c4cf32f83b33d3f4d7))
* add decay ([cb2fe2e](https://github.com/phyelds/phyelds/commit/cb2fe2ecb8e4e72bdddc73e3af144260e3dd5e00))
* add update on monitor ([a0d0210](https://github.com/phyelds/phyelds/commit/a0d0210b73c2f9f45284998c5f02a9d16242dd88))
* add VMAS integration  ([#7](https://github.com/phyelds/phyelds/issues/7)) ([972b127](https://github.com/phyelds/phyelds/commit/972b1274dd037c844fe9cb8b23686c98a9a1a8dc)), closes [#6](https://github.com/phyelds/phyelds/issues/6) [#6](https://github.com/phyelds/phyelds/issues/6) [#6](https://github.com/phyelds/phyelds/issues/6)
* align with main ([6c5922e](https://github.com/phyelds/phyelds/commit/6c5922ebc61522078d5e41707c6629fccd3b391b))
* complete the support for vmas ([055174c](https://github.com/phyelds/phyelds/commit/055174cb2d54584eb221cfcf4cbf84fdd4e08767))
* implement Vmas environment ([f603b26](https://github.com/phyelds/phyelds/commit/f603b2618ae5f2e78ba172b8ec84879b55a1d7e3))
* redesing the core abstraction of phyelds ([#6](https://github.com/phyelds/phyelds/issues/6)) ([bf954c6](https://github.com/phyelds/phyelds/commit/bf954c63ac2f70b4a975e0cdf850a9c8e06010fb))

### Dependency updates

* **deps:** add vmas ([c5ac124](https://github.com/phyelds/phyelds/commit/c5ac1245b46f26019dffeb4312f5e3433559cd17))

### Bug Fixes

* merge with master ([33fde55](https://github.com/phyelds/phyelds/commit/33fde55a9837f422872523ebc78cc48a8d119c7a))
* remove env as a default parameter ([0d02e73](https://github.com/phyelds/phyelds/commit/0d02e73e318a55e812d2314678dab9ed66db6acf))
* remove styling problems ([383acaf](https://github.com/phyelds/phyelds/commit/383acaf66a1efdedf2616d76498788f4694bdea4))

### Tests

* fix test to accept an env instead a list of nodes ([194e5e0](https://github.com/phyelds/phyelds/commit/194e5e0fdb487ccffaf85b89b6a67bfc95a66c3e))

### General maintenance

* add poetry lock in deps ([efe9b13](https://github.com/phyelds/phyelds/commit/efe9b135b757b0a94bd7f860806a4c23b9e8116b))
* add vmas_run mock ([d25d492](https://github.com/phyelds/phyelds/commit/d25d492d44e9f1df622567125b9537d17c2e1be6))
* **release:** 3.0.0 [skip ci] ([e46540f](https://github.com/phyelds/phyelds/commit/e46540f9da18aafde011bc3769719e14fab7cef7)), closes [#6](https://github.com/phyelds/phyelds/issues/6) [#6](https://github.com/phyelds/phyelds/issues/6)
* **release:** 3.1.0 [skip ci] ([5bd7d9c](https://github.com/phyelds/phyelds/commit/5bd7d9c1e5367e0f8c9af02cd7e45b2db91d61d9))
* update poetry ([03d3aff](https://github.com/phyelds/phyelds/commit/03d3affe5324d3fe09e723326c7749053c30ba42))
* update poetry ([08142c1](https://github.com/phyelds/phyelds/commit/08142c1259fa5d9be6e99229814d2384f12f83bf))

### Style improvements

* fix flake8 and pylint problems ([4ddc6c3](https://github.com/phyelds/phyelds/commit/4ddc6c3e1b2fd05402119855bccade952272fe29))
* remove unused imports ([71db194](https://github.com/phyelds/phyelds/commit/71db1949894cb26d9e317f89ff66c7bb712bb14d))
* remove useless parameter ([3a911d4](https://github.com/phyelds/phyelds/commit/3a911d463933758978ea8d34dc83334a7a3361d5))
* solve flake8 and pylint problems ([bece9ea](https://github.com/phyelds/phyelds/commit/bece9ea4b15dde550ce9b0597ec75a33932f81df))

## [3.2.0](https://github.com/phyelds/phyelds/compare/3.1.0...3.2.0) (2025-12-04)

### Features

* change rendering strategy, using monitors instead of events ([c7171e1](https://github.com/phyelds/phyelds/commit/c7171e1f52733aea31685d2a2e4ce553fcfa8163))

## [3.1.0](https://github.com/phyelds/phyelds/compare/3.0.0...3.1.0) (2025-12-03)

### Features

* add update on monitor ([7084cf2](https://github.com/phyelds/phyelds/commit/7084cf23a015456b21ef521ded9d12267ced347e))

### Style improvements

* remove useless parameter ([13eeb30](https://github.com/phyelds/phyelds/commit/13eeb30921cf68f2e2f6fdf62b9a4e2967f12ea8))

## [3.0.0](https://github.com/phyelds/phyelds/compare/2.6.1...3.0.0) (2025-12-03)

### ⚠ BREAKING CHANGES

* redesing the core abstraction of phyelds (#6)

### Features

* redesing the core abstraction of phyelds ([#6](https://github.com/phyelds/phyelds/issues/6)) ([b0b5e81](https://github.com/phyelds/phyelds/commit/b0b5e815c889deb7aabad3dc8d503d5a441a4ebd))

## [2.6.1](https://github.com/phyelds/phyelds/compare/2.6.0...2.6.1) (2025-08-24)

### Documentation

* write a more extensive README ([ab24563](https://github.com/phyelds/phyelds/commit/ab24563926a67e42f59f9841c9801d81c09d28e7))

## [2.6.0](https://github.com/phyelds/phyelds/compare/2.5.0...2.6.0) (2025-07-22)

### Features

* add monitors to execute actions before and after the simulation ([9cc08e1](https://github.com/phyelds/phyelds/commit/9cc08e1032638252d65bdd900fa0bde3e1bf07dc))

### Bug Fixes

* add simultor as monitor parameter ([afc5ffa](https://github.com/phyelds/phyelds/commit/afc5ffaa15971dddef521613b389d725aa75bf10))

### General maintenance

* add docstrings ([c030544](https://github.com/phyelds/phyelds/commit/c030544f8200599b56ced9d9b9f8c9962aa6153b))
* fix pylint ([ce8c395](https://github.com/phyelds/phyelds/commit/ce8c395968c86c758e09deb0f838bfed7e21f730))

## [2.5.0](https://github.com/phyelds/phyelds/compare/2.4.0...2.5.0) (2025-06-17)

### Features

* add any and all in Field ([6c93c62](https://github.com/phyelds/phyelds/commit/6c93c623ef88314c6bd60089c41a93d2d51a48f7))

### Tests

* add test about not healing factor of normal gossip ([c095157](https://github.com/phyelds/phyelds/commit/c0951579ba61c4adc45e9acf5eec7c66c2013234))

## [2.4.0](https://github.com/phyelds/phyelds/compare/2.3.1...2.4.0) (2025-05-25)

### Features

* add gossip functions ([9f84ab2](https://github.com/phyelds/phyelds/commit/9f84ab2adf7793f5c557ad00301c91b6ebb6cb38))

### Bug Fixes

* avoid to run aggregate program when a node it is not in the environment ([9ece149](https://github.com/phyelds/phyelds/commit/9ece14944bfa87a21b37d5f96769bde6b6274f2f))

### General maintenance

* fix pre commit ([f49a2c2](https://github.com/phyelds/phyelds/commit/f49a2c21cfc8a2d92c08ad28bc9528e5a7e70003))

### Style improvements

* add a space in simulator ([f6956f5](https://github.com/phyelds/phyelds/commit/f6956f58c26f8fabe47ac3a490a2f36ad446082a))

## [2.3.1](https://github.com/phyelds/phyelds/compare/2.3.0...2.3.1) (2025-05-19)

### Bug Fixes

* remove useless prints ([984d46d](https://github.com/phyelds/phyelds/commit/984d46d71a9ad900ffad6d27ab657b8621f3591e))

## [2.3.0](https://github.com/phyelds/phyelds/compare/2.2.1...2.3.0) (2025-05-19)

### Features

* implement csv exporter to export simulation data ([83daedf](https://github.com/phyelds/phyelds/commit/83daedfe9dd9e8d9ca7c55dc6899bd4982636d76))

### Dependency updates

* **deps:** add pandas dependency ([477203d](https://github.com/phyelds/phyelds/commit/477203d0035cf40739241bd67970b18679dbf162))
* **deps:** add pre-commit dependecy ([6d6ea96](https://github.com/phyelds/phyelds/commit/6d6ea96c47b567f270dbeae4e28025462295ee8f))

### Bug Fixes

* add node outputs in node data ([802bc84](https://github.com/phyelds/phyelds/commit/802bc84241b9ddb22dfa8d492fa857ccb8e21021))

### General maintenance

* add pre-commit configuration to install verification hook ([33aad23](https://github.com/phyelds/phyelds/commit/33aad238fb0d0e04ee61438359859ad70a125167))
* overview of phyelds performance ([260ea6a](https://github.com/phyelds/phyelds/commit/260ea6ac4426e8bef1ad68e0880624261545c74a))

## [2.2.1](https://github.com/phyelds/phyelds/compare/2.2.0...2.2.1) (2025-05-15)

### Bug Fixes

* passing parameters to aggregate program also in rounds after the first ([e490684](https://github.com/phyelds/phyelds/commit/e490684185b6ae99829d13eb63c99da3c1d3beb2))

## [2.2.0](https://github.com/phyelds/phyelds/compare/2.1.0...2.2.0) (2025-05-15)

### Features

* now it is possible to pass arguments to the aggregate program ([bedbeaf](https://github.com/phyelds/phyelds/commit/bedbeaf4cba2694d88023c4cf94b4c33b24b5d6c))

## [2.1.0](https://github.com/phyelds/phyelds/compare/2.0.0...2.1.0) (2025-05-15)

### Features

* add store operation as device abstraction ([abbc5f4](https://github.com/phyelds/phyelds/commit/abbc5f4219269165d20ad0bb469c7cce537a2678))

### Style improvements

* better style for linters:) ([bb77d92](https://github.com/phyelds/phyelds/commit/bb77d92699211dc0bf0af6c44a126def1184cc72))

## [2.0.0](https://github.com/phyelds/phyelds/compare/1.6.0...2.0.0) (2025-05-14)

### ⚠ BREAKING CHANGES

* change elect_leader in elect_leaders

### Features

* add map in Field ([d955e5f](https://github.com/phyelds/phyelds/commit/d955e5fe279b75f6e3f7fc9ebf3c6c65189f82d0))
* change elect_leader in elect_leaders ([b9ef4d3](https://github.com/phyelds/phyelds/commit/b9ef4d3cfc7c015bbc75dac0f58ed268149a9b48))

## [1.6.0](https://github.com/phyelds/phyelds/compare/1.5.0...1.6.0) (2025-05-13)

### Features

* change neighbors distance in order to do not need position ([a07282a](https://github.com/phyelds/phyelds/commit/a07282a1d15b18c6b711bb645170039b8e49e4db))

## [1.5.0](https://github.com/phyelds/phyelds/compare/1.4.0...1.5.0) (2025-05-13)

### Features

* add schedule_progra_for_all ([dccddb1](https://github.com/phyelds/phyelds/commit/dccddb132aae51e0d07a6478af53227d175279ed))

## [1.4.0](https://github.com/phyelds/phyelds/compare/1.3.0...1.4.0) (2025-05-13)

### Features

* avoid global variable but prefer context variable for thread safety ([17c43f0](https://github.com/phyelds/phyelds/commit/17c43f0cebf106e2092fe3871f2e3d9d60758bd9))
* clean-up engine state and mutable engine ([4b60e9a](https://github.com/phyelds/phyelds/commit/4b60e9a9c6a18855c9161c8e84bb61b723b9bdf7))

### Refactoring

* prefer using set inside the runner ([66452f0](https://github.com/phyelds/phyelds/commit/66452f0f14aeafe2f8c2a5f47a5b78e609628a3a))

## [1.3.0](https://github.com/phyelds/phyelds/compare/1.2.4...1.3.0) (2025-05-13)

### Features

* add data for all node in the environment ([0d65c3d](https://github.com/phyelds/phyelds/commit/0d65c3daa6e61bb8134aa5d483dfeda4aad07735))

## [1.2.4](https://github.com/phyelds/phyelds/compare/1.2.3...1.2.4) (2025-05-13)

### Bug Fixes

* **tests:** remove useless test about no neighborhood ([e8e56c6](https://github.com/phyelds/phyelds/commit/e8e56c69385021239a62fc0901e77b69407a96c1))

### Tests

* add more on test_runner ([28ea491](https://github.com/phyelds/phyelds/commit/28ea49125dd252e2a8728b5d8728304331a8c52f))
* minor on test ([5ed7448](https://github.com/phyelds/phyelds/commit/5ed7448033788faa15cc3fe0f1de714162dd4579))

### Build and continuous integration

* add linting checks also with flake8 ([33a67de](https://github.com/phyelds/phyelds/commit/33a67de91343bd5444c270d8da99c13cbf29eb37))

### Style improvements

* fix unused imports from calculus ([98f6a1a](https://github.com/phyelds/phyelds/commit/98f6a1a8a422d5d43d448f51c5f305f439dd5e0a))
* follow flake8 guidelines ([f340934](https://github.com/phyelds/phyelds/commit/f340934f6ca05c6147bfa32fb96fcbe1957748ce))
* reduce pylint problems ([f1fb55a](https://github.com/phyelds/phyelds/commit/f1fb55aabf5fafe9917339b31af43048d6853ed7))
* remove unused imports ([d17aea6](https://github.com/phyelds/phyelds/commit/d17aea65a9ae09269b2483a9a758ba2e8779479c))
* remove unused variable ([5babb4a](https://github.com/phyelds/phyelds/commit/5babb4a5e707580762047f1f2c424211dd40b9cb))

### Refactoring

* **library:** move the distances to a proper library ([261c372](https://github.com/phyelds/phyelds/commit/261c372a912d5f063a84056b86c698cd8b48078e))

## [1.2.3](https://github.com/phyelds/phyelds/compare/1.2.2...1.2.3) (2025-05-13)

### Bug Fixes

* remove context from leader election, now using new API ([93facbe](https://github.com/phyelds/phyelds/commit/93facbea61ae08f77bce218b069db945723397e5))

## [1.2.2](https://github.com/phyelds/phyelds/compare/1.2.1...1.2.2) (2025-05-12)

### Bug Fixes

* add more test for deployments ([f28311e](https://github.com/phyelds/phyelds/commit/f28311e2af45b831e296326e1d72c784412dac4b))
* remove src from package in test ([af695b1](https://github.com/phyelds/phyelds/commit/af695b17e31116e6d5b4d148a5e090c1e12911c0))

### Tests

* add test to main abstraction of simulator ([811310b](https://github.com/phyelds/phyelds/commit/811310bcb452718335c264faffb0575646937812))

## [1.2.1](https://github.com/phyelds/phyelds/compare/1.2.0...1.2.1) (2025-05-12)

### Documentation

* better README ([249c731](https://github.com/phyelds/phyelds/commit/249c7318394615dbcd88023524af84e33030f255))

## [1.2.0](https://github.com/phyelds/phyelds/compare/1.1.4...1.2.0) (2025-05-12)

### Features

* add context as an implicit input of the program (simplify all the other operations) ([08d97e4](https://github.com/phyelds/phyelds/commit/08d97e452fceb0d67587996656543834912bc0d9))
* add reset_engine in core library ([137bd24](https://github.com/phyelds/phyelds/commit/137bd242cbae7f8477b76d65825e725caccefbc1))

### Bug Fixes

* rmeove global reset index, minors on style ([57e8fed](https://github.com/phyelds/phyelds/commit/57e8fedf35ecc7b7ae7bd2e6f47f41f167eb8d35))

### Tests

* add fixure for tests ([c1c9e3d](https://github.com/phyelds/phyelds/commit/c1c9e3da930625505feab41a3f3efae7b4df2892))

### General maintenance

* remove example in core phyelds ([72947c4](https://github.com/phyelds/phyelds/commit/72947c478e1caa4e0bd3a20e6af110c9852001c1))

## [1.1.4](https://github.com/phyelds/phyelds/compare/1.1.3...1.1.4) (2025-05-12)

### Bug Fixes

* update gradient if I'm the leader ([237e14a](https://github.com/phyelds/phyelds/commit/237e14a29c9d2a37d6a6e61935d0ae00564550b7))

## [1.1.3](https://github.com/phyelds/phyelds/compare/1.1.2...1.1.3) (2025-05-12)

### Bug Fixes

* elect leader now works ([07ef7ba](https://github.com/phyelds/phyelds/commit/07ef7ba9b97e9aac682f0288dea6154409dfb3c7))

### Style improvements

* better style for pylint :) ([d217c4c](https://github.com/phyelds/phyelds/commit/d217c4cf1ba8cccf40139b45779ec4e1667e0649))

## [1.1.2](https://github.com/phyelds/phyelds/compare/1.1.1...1.1.2) (2025-05-12)

### Bug Fixes

* fix min with default, now it works with any data structure ([2613ec3](https://github.com/phyelds/phyelds/commit/2613ec338ff078facbd17f2ec305cbbf1b0ea122))

### Tests

* add tests for min_with_default functionality ([da68ac7](https://github.com/phyelds/phyelds/commit/da68ac7194047f6f8ed2922719af594faa15bad2))

### General maintenance

* **test:** remove useless print ([ba532f0](https://github.com/phyelds/phyelds/commit/ba532f0577484661d59b7b6b19219a13391fdf2b))

### Style improvements

* better style for pylint :) ([314d3b8](https://github.com/phyelds/phyelds/commit/314d3b8288ecfc6a198890fbdc5718efe67e313d))

## [1.1.1](https://github.com/phyelds/phyelds/compare/1.1.0...1.1.1) (2025-05-09)

### Bug Fixes

* min_with_default now works ([5b2a516](https://github.com/phyelds/phyelds/commit/5b2a516eec5dd1f11edbc423dfcc5fbcdefbfcc0))

### General maintenance

* update name in readme ([e07a1e3](https://github.com/phyelds/phyelds/commit/e07a1e334fdf5510283ef0d9d1514d9dcd07b8a4))

## [1.1.0](https://github.com/phyelds/phyelds/compare/1.0.0...1.1.0) (2025-05-09)

### Features

* implement empty neighborhood ([3ee1468](https://github.com/phyelds/phyelds/commit/3ee146817d67dd2df433cae2b54baa371a5aeae5))

## 1.0.0 (2025-05-09)

### Features

* a working version of fieldpy ([f0466d6](https://github.com/phyelds/phyelds/commit/f0466d6ab3e52d443590c4900015162894da9fd8))
* add poetry requirement ([a79f80d](https://github.com/phyelds/phyelds/commit/a79f80d4a21eb27fd9aafaa1053b466ad9990d0b))
* add semantic release ([24a0318](https://github.com/phyelds/phyelds/commit/24a0318548710530e5a753b96234b2a049dc2e25))
* rename project, fieldpy --> phyelds ([8009d73](https://github.com/phyelds/phyelds/commit/8009d7373b57e94b414dee5036f8d4f875ead49b))

### Bug Fixes

* fix poetry config ([3b4dfdf](https://github.com/phyelds/phyelds/commit/3b4dfdf2b270458ee0e1bee26b20c79a8ec72df9))

### Tests

* add more on remember ([e053eee](https://github.com/phyelds/phyelds/commit/e053eeeecfedd44207b9df420a74eba7234c6f4e))
* add simple remember tests ([2a31b71](https://github.com/phyelds/phyelds/commit/2a31b710ab3ff2b15716aea363d75f3148dfaca2))
* fix wrong tests ([87299f6](https://github.com/phyelds/phyelds/commit/87299f69c8d0ffc8d98e3b4d0354f81e705cae12))
* more on Field testing ([3406649](https://github.com/phyelds/phyelds/commit/34066498f00c3970480bec1b15f907c72cacf6d3))
* more on neighbors ([0a2d8dd](https://github.com/phyelds/phyelds/commit/0a2d8dd824bac5dbcf21d24e269b1d787c1c92f4))

### Build and continuous integration

* add coverage ([74836b6](https://github.com/phyelds/phyelds/commit/74836b66511d3f82e7bab363ed32688887eea059))
* add linters ([b28fda7](https://github.com/phyelds/phyelds/commit/b28fda75032778e1474c2d308194862e41e9cbd0))
* add src pacakge ([2be1f60](https://github.com/phyelds/phyelds/commit/2be1f60e195d1438731653e418eaa7ca83e7dffc))
* add tentative ci ([bff49ab](https://github.com/phyelds/phyelds/commit/bff49ab609d7de33992a355d56762be2cf509722))
* fix pylint ([796abe5](https://github.com/phyelds/phyelds/commit/796abe5bb450f75ea042cacbf4fbc3ac06cb2f5c))
* fix python version ([64ab360](https://github.com/phyelds/phyelds/commit/64ab360de63993874fefffb66386d0c30ad6367e))
* init poetry ([79cd343](https://github.com/phyelds/phyelds/commit/79cd343d8a1fcaad9a0e2701d35a150dbb1f0555))
* put the right supported version ([f034807](https://github.com/phyelds/phyelds/commit/f034807f1690e4e921ad5a44016c27d9ec4d6ee6))
* setup CI to release on pypi ([558bacf](https://github.com/phyelds/phyelds/commit/558bacfa8e7d0582dc9f587e45b65d06788e41d8))

### General maintenance

* add changelog ([77e027d](https://github.com/phyelds/phyelds/commit/77e027d80a3cde03abb1ccc5547d7d8574dc6ec2))
* add classifiers ([231b02e](https://github.com/phyelds/phyelds/commit/231b02ebb6eba304467ef7d75535823142560a49))
* add license ([ca6cacf](https://github.com/phyelds/phyelds/commit/ca6cacfdf1a4716f7538552463a19a0f4ab57e1c))
* add requirements in tracking ([02e1666](https://github.com/phyelds/phyelds/commit/02e16663d663e2afcf98cd1b595dd27efc5eca01))
* put a description in the readme for features ([9b540ad](https://github.com/phyelds/phyelds/commit/9b540ada934010b90a5c5e72b50d94362cea0f59))
* remove example from codebase ([77aef27](https://github.com/phyelds/phyelds/commit/77aef276be5a502eea010b6e3dac843876138811))

### Style improvements

* add flake8 ([c71b3cf](https://github.com/phyelds/phyelds/commit/c71b3cfe2b50ff6f7761061991179f67c752771f))
* fix all pylint rules ([e822d5e](https://github.com/phyelds/phyelds/commit/e822d5e732e9fd25ee463848897843d750265b45))
* linting using ruff ([949f25d](https://github.com/phyelds/phyelds/commit/949f25de4aa1f48b12da4ecf4b57671d309d6f90))
* remove unused imports ([d6d684c](https://github.com/phyelds/phyelds/commit/d6d684c7717269c8ef5dfa925e49dd9901c13459))
* remove useless print ([ddd1872](https://github.com/phyelds/phyelds/commit/ddd18725bc9aade332ce45b9c0f6b348a467359e))

### Refactoring

* better names, better style, better engine ([10e8a88](https://github.com/phyelds/phyelds/commit/10e8a8879881bf5d7ad3a5a5efeb13414a9013b2))

# CHANGELOG
