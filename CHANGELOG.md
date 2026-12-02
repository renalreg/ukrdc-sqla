# Changelog

## [6.0.0](https://github.com/renalreg/ukrdc-sqla/compare/v5.3.2...v6.0.0) (2026-12-02)


### ⚠ BREAKING CHANGES

* **UK-224:** Update Process to use Alembic
* **models:** updated models to be more in line with the current database/ preperation for adding alembic

### Features

* add source column to errordb messages ([#229](https://github.com/renalreg/ukrdc-sqla/issues/229)) ([2ec99e0](https://github.com/renalreg/ukrdc-sqla/commit/2ec99e014565b4213b25181c458148777b5ae7df))
* add tp and rrt code lookup proxies to pvdata ([529f0a4](https://github.com/renalreg/ukrdc-sqla/commit/529f0a47a80fa6d0a2d6567714b49e615b72c641))
* add tp and rrt code lookup proxies to pvdata ([b216bb3](https://github.com/renalreg/ukrdc-sqla/commit/b216bb317aa513d4c2f0d68095413ffc907563a9))
* added satellite map to the models ([#92](https://github.com/renalreg/ukrdc-sqla/issues/92)) ([b1c5cbf](https://github.com/renalreg/ukrdc-sqla/commit/b1c5cbf8ba0e9f2fbbb363aec4ac33809c38d670))
* **alembic:** updated alembic and fixed tests, now migrations use a shared set of files to reduce file bulk ([756f8eb](https://github.com/renalreg/ukrdc-sqla/commit/756f8eb34bcda58ec0542989ca9ed508a38a8426))
* **DM-9:** Registry Codes - Add Coding Standards Table ([#161](https://github.com/renalreg/ukrdc-sqla/issues/161)) ([a34f477](https://github.com/renalreg/ukrdc-sqla/commit/a34f4776237a63acd614e9b85b2ae1cfae6f4885))
* **models:** updated models to be more in line with the current database/ preperation for adding alembic ([9a5ede3](https://github.com/renalreg/ukrdc-sqla/commit/9a5ede32899fa98757ad22a4cdb64eeff79b938b))
* **TNG-1173:** UKRDC Models - Tidying ([#117](https://github.com/renalreg/ukrdc-sqla/issues/117)) ([8e291c3](https://github.com/renalreg/ukrdc-sqla/commit/8e291c3a739c3724445e18c0f975890435f2dca7))
* **TNG-1186:** ErrorDB - Use Standard Models ([#125](https://github.com/renalreg/ukrdc-sqla/issues/125)) ([ad166dc](https://github.com/renalreg/ukrdc-sqla/commit/ad166dc45d4a2a02df32ce6d23f6b6cb64f2a5d3))
* **TYPES:** added extra types ([#184](https://github.com/renalreg/ukrdc-sqla/issues/184)) ([297d420](https://github.com/renalreg/ukrdc-sqla/commit/297d42088e86699efc656613fbda7a713fa84c10))
* **UK-197:** ([#164](https://github.com/renalreg/ukrdc-sqla/issues/164)) ([8ddff38](https://github.com/renalreg/ukrdc-sqla/commit/8ddff38a39d14d311e3d0516f935daec53974bfd))
* **UK-208:** SQLA - Develop method to add properties to a model with delayed calculations ([5593956](https://github.com/renalreg/ukrdc-sqla/commit/559395608c1b05caeaeaf3b8b81d632448e0f8db))
* **UK-214:** UKRDC Models - Remove FK from FamilyDoctors ([#228](https://github.com/renalreg/ukrdc-sqla/issues/228)) ([5327076](https://github.com/renalreg/ukrdc-sqla/commit/53270769bd08ab807c8db8ea7d11e6e52e5c7793))
* **UK-224:** Update Process to use Alembic ([ed6a50b](https://github.com/renalreg/ukrdc-sqla/commit/ed6a50b88bfaa85ce8ec619d69447e2142b517eb))
* **UK-29:** added flag to disable for specific sending facilities ([#182](https://github.com/renalreg/ukrdc-sqla/issues/182)) ([edcc791](https://github.com/renalreg/ukrdc-sqla/commit/edcc79195ad43c6424abf449446a29a03a9f3d37))
* **UK-29:** RADAR Extract - Restrict RADAR Exports ([#171](https://github.com/renalreg/ukrdc-sqla/issues/171)) ([3a672d0](https://github.com/renalreg/ukrdc-sqla/commit/3a672d01217d885f69deb25e2ebd1c1b059cfa63))
* **UK-355:** Add get_facility_parent_unit facility relationship helper ([7d7ff27](https://github.com/renalreg/ukrdc-sqla/commit/7d7ff27f8bb0e4e3d2cb11d52ad32f036d0913b3))
* **UK-355:** add get_facility_parent_unit to facilities.py ([708f635](https://github.com/renalreg/ukrdc-sqla/commit/708f6351f8cdad477c67880243e6cebd1e217872))
* **UK-356:** add RADAR and PatientNumberOrganizationType constants ([#214](https://github.com/renalreg/ukrdc-sqla/issues/214)) ([308aafc](https://github.com/renalreg/ukrdc-sqla/commit/308aafc7422142d705e3f0281c72918ad626d00a))
* **UK-375:** swapped boolean field for array text field ([#185](https://github.com/renalreg/ukrdc-sqla/issues/185)) ([719694f](https://github.com/renalreg/ukrdc-sqla/commit/719694f15fee3fdb828d73fb70fa4855a1bba170))
* **UK-408:** Delete Facility Table, Rename Facility_New ([265d3e4](https://github.com/renalreg/ukrdc-sqla/commit/265d3e4710ec0bd2d525767fb844939bce8623e5))
* **UK-422:** add auditdb models ([52d6f30](https://github.com/renalreg/ukrdc-sqla/commit/52d6f3082559771ee394a0f4c5a22c0ae8a2f9c7))
* **UK-440:** update char lengths to match db and increased to match the schema ([959aef8](https://github.com/renalreg/ukrdc-sqla/commit/959aef8f964b44057572bdc5d4a61063ac999361))
* **UK-441:** JTRACE - more updates ([7266fe5](https://github.com/renalreg/ukrdc-sqla/commit/7266fe5500296d97393981d4a50dca5e4a132b3d))
* **UK-441:** JTRACE - Update DB to change from CHAR to VARCHAR ([#219](https://github.com/renalreg/ukrdc-sqla/issues/219)) ([50c2ae3](https://github.com/renalreg/ukrdc-sqla/commit/50c2ae3c460ac2fafa35cec8ad7791060e658dc3))
* **UK-451:** UKRDC DB - Database Indexes ([e58f1fe](https://github.com/renalreg/ukrdc-sqla/commit/e58f1fe72a0d896084a24f12c5dde8d0282563fc))


### Bug Fixes

* add deptry and missing dependencies, fix ruff linting, move envs to 3.12 ([#174](https://github.com/renalreg/ukrdc-sqla/issues/174)) ([7cc01b0](https://github.com/renalreg/ukrdc-sqla/commit/7cc01b0d34f22d51828c17112b8de9f52ad88e96))
* bad checkout version ([4f2ae6d](https://github.com/renalreg/ukrdc-sqla/commit/4f2ae6da9db174542be85a8f410ebc551f90c9a6))
* corrected version fix ([96fadab](https://github.com/renalreg/ukrdc-sqla/commit/96fadab13f696e29aa96a3a589aca7dc72030238))
* **deps:** moved deps to optional ([f4e3d15](https://github.com/renalreg/ukrdc-sqla/commit/f4e3d15ac3c474bbecfeb5fcea208e084b6fe8a1))
* fixed defaults and remove nullable ([533d1f8](https://github.com/renalreg/ukrdc-sqla/commit/533d1f8c2cf8803de8b04080205d6d2f4d199335))
* **git action:** fix(git action):  ([89c2474](https://github.com/renalreg/ukrdc-sqla/commit/89c247456c3205cc752fab427365059b76c3f531))
* **models:** enum correction ([#223](https://github.com/renalreg/ukrdc-sqla/issues/223)) ([6b72386](https://github.com/renalreg/ukrdc-sqla/commit/6b72386a8d201948f7e6983cd6ff2430528fb803))
* **models:** missing timestamps ([f10efa9](https://github.com/renalreg/ukrdc-sqla/commit/f10efa9fa9ba7d5e74dcc220b6ca7a221443e918))
* **models:** removed non unique from ukrdc models ([#234](https://github.com/renalreg/ukrdc-sqla/issues/234)) ([f1c9451](https://github.com/renalreg/ukrdc-sqla/commit/f1c945133a243ba3d9f2ffe2a0d8317286ec64fa))
* **models:** removed unique ([887a74b](https://github.com/renalreg/ukrdc-sqla/commit/887a74b39113e71c54ac400228e7b331625d9a8e))
* **models:** revert removal of uniques ([78d462a](https://github.com/renalreg/ukrdc-sqla/commit/78d462af047dc211f456c3c76d7786b39b43e680))
* **mypy-errors:** fixed type hints of relationship columns ([a31895c](https://github.com/renalreg/ukrdc-sqla/commit/a31895c7f1211dcabcf03e36bedfc3430dce2594))
* **readme:** added to readme ([#189](https://github.com/renalreg/ukrdc-sqla/issues/189)) ([a2443c3](https://github.com/renalreg/ukrdc-sqla/commit/a2443c3bc3d71430b27930facd8bb11d0373c7dc))
* **TYPES:** fixed type hinting for mappe column of array type ([#167](https://github.com/renalreg/ukrdc-sqla/issues/167)) ([c222772](https://github.com/renalreg/ukrdc-sqla/commit/c222772dd75c904112f38f3e0fe64a33e4e7027a))
* use Optional in type annotation ([5ae8645](https://github.com/renalreg/ukrdc-sqla/commit/5ae86452850e93cbf74995131af75f13ae22deaa))

## [5.3.2](https://github.com/renalreg/ukrdc-sqla/compare/v5.3.1...v5.3.2) (2026-12-02)


### Bug Fixes

* **models:** removed non unique from ukrdc models ([#234](https://github.com/renalreg/ukrdc-sqla/issues/234)) ([f1c9451](https://github.com/renalreg/ukrdc-sqla/commit/f1c945133a243ba3d9f2ffe2a0d8317286ec64fa))

## [5.3.1](https://github.com/renalreg/ukrdc-sqla/compare/v5.3.0...v5.3.1) (2026-12-02)


### Bug Fixes

* **models:** removed unique ([887a74b](https://github.com/renalreg/ukrdc-sqla/commit/887a74b39113e71c54ac400228e7b331625d9a8e))

## [5.3.0](https://github.com/renalreg/ukrdc-sqla/compare/v5.2.2...v5.3.0) (2026-11-18)


### Features

* add source column to errordb messages ([#229](https://github.com/renalreg/ukrdc-sqla/issues/229)) ([2ec99e0](https://github.com/renalreg/ukrdc-sqla/commit/2ec99e014565b4213b25181c458148777b5ae7df))
* **alembic:** updated alembic and fixed tests, now migrations use a shared set of files to reduce file bulk ([756f8eb](https://github.com/renalreg/ukrdc-sqla/commit/756f8eb34bcda58ec0542989ca9ed508a38a8426))
* **UK-214:** UKRDC Models - Remove FK from FamilyDoctors ([#228](https://github.com/renalreg/ukrdc-sqla/issues/228)) ([5327076](https://github.com/renalreg/ukrdc-sqla/commit/53270769bd08ab807c8db8ea7d11e6e52e5c7793))
* **UK-451:** UKRDC DB - Database Indexes ([e58f1fe](https://github.com/renalreg/ukrdc-sqla/commit/e58f1fe72a0d896084a24f12c5dde8d0282563fc))

## [5.2.2](https://github.com/renalreg/ukrdc-sqla/compare/v5.2.1...v5.2.2) (2026-10-29)


### Bug Fixes

* **models:** enum correction ([#223](https://github.com/renalreg/ukrdc-sqla/issues/223)) ([6b72386](https://github.com/renalreg/ukrdc-sqla/commit/6b72386a8d201948f7e6983cd6ff2430528fb803))

## [5.2.1](https://github.com/renalreg/ukrdc-sqla/compare/v5.2.0...v5.2.1) (2026-10-29)


### Bug Fixes

* **models:** missing timestamps ([f10efa9](https://github.com/renalreg/ukrdc-sqla/commit/f10efa9fa9ba7d5e74dcc220b6ca7a221443e918))

## [5.2.0](https://github.com/renalreg/ukrdc-sqla/compare/v5.1.0...v5.2.0) (2026-10-28)


### Features

* **UK-408:** Delete Facility Table, Rename Facility_New ([265d3e4](https://github.com/renalreg/ukrdc-sqla/commit/265d3e4710ec0bd2d525767fb844939bce8623e5))
* **UK-440:** update char lengths to match db and increased to match the schema ([959aef8](https://github.com/renalreg/ukrdc-sqla/commit/959aef8f964b44057572bdc5d4a61063ac999361))
* **UK-441:** JTRACE - more updates ([7266fe5](https://github.com/renalreg/ukrdc-sqla/commit/7266fe5500296d97393981d4a50dca5e4a132b3d))
* **UK-441:** JTRACE - Update DB to change from CHAR to VARCHAR ([#219](https://github.com/renalreg/ukrdc-sqla/issues/219)) ([50c2ae3](https://github.com/renalreg/ukrdc-sqla/commit/50c2ae3c460ac2fafa35cec8ad7791060e658dc3))

## [5.1.0](https://github.com/renalreg/ukrdc-sqla/compare/v5.0.1...v5.1.0) (2026-10-26)


### Features

* **UK-356:** add RADAR and PatientNumberOrganizationType constants ([#214](https://github.com/renalreg/ukrdc-sqla/issues/214)) ([308aafc](https://github.com/renalreg/ukrdc-sqla/commit/308aafc7422142d705e3f0281c72918ad626d00a))

## [5.0.1](https://github.com/renalreg/ukrdc-sqla/compare/v5.0.0...v5.0.1) (2026-10-21)


### Bug Fixes

* **deps:** moved deps to optional ([f4e3d15](https://github.com/renalreg/ukrdc-sqla/commit/f4e3d15ac3c474bbecfeb5fcea208e084b6fe8a1))

## [5.0.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.9.0...v5.0.0) (2026-10-21)


### ⚠ BREAKING CHANGES

* **UK-224:** Update Process to use Alembic
* **models:** updated models to be more in line with the current database/ preperation for adding alembic

### Features

* **models:** updated models to be more in line with the current database/ preperation for adding alembic ([9a5ede3](https://github.com/renalreg/ukrdc-sqla/commit/9a5ede32899fa98757ad22a4cdb64eeff79b938b))
* **UK-224:** Update Process to use Alembic ([ed6a50b](https://github.com/renalreg/ukrdc-sqla/commit/ed6a50b88bfaa85ce8ec619d69447e2142b517eb))


### Bug Fixes

* **git action:** fix(git action):  ([89c2474](https://github.com/renalreg/ukrdc-sqla/commit/89c247456c3205cc752fab427365059b76c3f531))

## [4.9.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.8.0...v4.9.0) (2026-10-07)


### Features

* **UK-422:** add auditdb models ([52d6f30](https://github.com/renalreg/ukrdc-sqla/commit/52d6f3082559771ee394a0f4c5a22c0ae8a2f9c7))

## [4.8.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.7.0...v4.8.0) (2026-09-23)


### Features

* **TYPES:** added extra types ([#184](https://github.com/renalreg/ukrdc-sqla/issues/184)) ([297d420](https://github.com/renalreg/ukrdc-sqla/commit/297d42088e86699efc656613fbda7a713fa84c10))

## [4.7.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.6.1...v4.7.0) (2026-09-15)


### Features

* **UK-355:** Add get_facility_parent_unit facility relationship helper ([7d7ff27](https://github.com/renalreg/ukrdc-sqla/commit/7d7ff27f8bb0e4e3d2cb11d52ad32f036d0913b3))
* **UK-355:** add get_facility_parent_unit to facilities.py ([708f635](https://github.com/renalreg/ukrdc-sqla/commit/708f6351f8cdad477c67880243e6cebd1e217872))

## [4.6.1](https://github.com/renalreg/ukrdc-sqla/compare/v4.6.0...v4.6.1) (2026-09-01)


### Bug Fixes

* **readme:** added to readme ([#189](https://github.com/renalreg/ukrdc-sqla/issues/189)) ([a2443c3](https://github.com/renalreg/ukrdc-sqla/commit/a2443c3bc3d71430b27930facd8bb11d0373c7dc))

## [4.6.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.5.0...v4.6.0) (2026-08-27)


### Features

* **UK-375:** swapped boolean field for array text field ([#185](https://github.com/renalreg/ukrdc-sqla/issues/185)) ([719694f](https://github.com/renalreg/ukrdc-sqla/commit/719694f15fee3fdb828d73fb70fa4855a1bba170))

## [4.5.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.4.0...v4.5.0) (2026-08-06)


### Features

* **UK-29:** added flag to disable for specific sending facilities ([#182](https://github.com/renalreg/ukrdc-sqla/issues/182)) ([edcc791](https://github.com/renalreg/ukrdc-sqla/commit/edcc79195ad43c6424abf449446a29a03a9f3d37))

## [4.4.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.3.1...v4.4.0) (2026-08-06)


### Features

* **UK-208:** SQLA - Develop method to add properties to a model with delayed calculations ([5593956](https://github.com/renalreg/ukrdc-sqla/commit/559395608c1b05caeaeaf3b8b81d632448e0f8db))


### Bug Fixes

* add deptry and missing dependencies, fix ruff linting, move envs to 3.12 ([#174](https://github.com/renalreg/ukrdc-sqla/issues/174)) ([7cc01b0](https://github.com/renalreg/ukrdc-sqla/commit/7cc01b0d34f22d51828c17112b8de9f52ad88e96))

## [4.3.1](https://github.com/renalreg/ukrdc-sqla/compare/v4.3.0...v4.3.1) (2026-08-05)


### Bug Fixes

* fixed defaults and remove nullable ([533d1f8](https://github.com/renalreg/ukrdc-sqla/commit/533d1f8c2cf8803de8b04080205d6d2f4d199335))

## [4.3.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.2.2...v4.3.0) (2026-08-05)


### Features

* **UK-29:** RADAR Extract - Restrict RADAR Exports ([#171](https://github.com/renalreg/ukrdc-sqla/issues/171)) ([3a672d0](https://github.com/renalreg/ukrdc-sqla/commit/3a672d01217d885f69deb25e2ebd1c1b059cfa63))

## [4.2.2](https://github.com/renalreg/ukrdc-sqla/compare/v4.2.1...v4.2.2) (2026-08-05)


### Bug Fixes

* **mypy-errors:** fixed type hints of relationship columns ([a31895c](https://github.com/renalreg/ukrdc-sqla/commit/a31895c7f1211dcabcf03e36bedfc3430dce2594))

## [4.2.1](https://github.com/renalreg/ukrdc-sqla/compare/v4.2.0...v4.2.1) (2026-07-02)


### Bug Fixes

* **TYPES:** fixed type hinting for mappe column of array type ([#167](https://github.com/renalreg/ukrdc-sqla/issues/167)) ([c222772](https://github.com/renalreg/ukrdc-sqla/commit/c222772dd75c904112f38f3e0fe64a33e4e7027a))

## [4.2.0](https://github.com/renalreg/ukrdc-sqla/compare/v4.1.0...v4.2.0) (2026-07-02)


### Features

* **UK-197:** ([#164](https://github.com/renalreg/ukrdc-sqla/issues/164)) ([8ddff38](https://github.com/renalreg/ukrdc-sqla/commit/8ddff38a39d14d311e3d0516f935daec53974bfd))
