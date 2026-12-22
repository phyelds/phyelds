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
