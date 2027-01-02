# Changelog

## [0.4.1](https://github.com/hemocyte/limulus/compare/v0.4.0...v0.4.1) (2027-01-02)
<!-- birgus: 3c608942f2fc043d7b2fab6ad0d4ee6b5620dae9 -->

### Bug Fixes

* count the work of the checks in the limit on steps ([#60](https://github.com/hemocyte/limulus/issues/60)) ([3c60894](https://github.com/hemocyte/limulus/commit/3c608942f2fc043d7b2fab6ad0d4ee6b5620dae9))

## [0.4.0](https://github.com/hemocyte/limulus/compare/v0.3.0...v0.4.0) (2027-01-02)
<!-- birgus: 90fa0226622673699d79017e7dbe2e6bae22e40c -->

### Features

* tell callers of the library how much work a check took ([#52](https://github.com/hemocyte/limulus/issues/52)) ([4000467](https://github.com/hemocyte/limulus/commit/400046746ccd8612fdeaf0a3d6afa5d02a3a09db))

### Bug Fixes

* don't install a program that stops with an error when it starts ([#51](https://github.com/hemocyte/limulus/issues/51)) ([10673f7](https://github.com/hemocyte/limulus/commit/10673f731625fda2893c025a04299e8d84e826fa))
* count more of the work in the limit on steps ([#56](https://github.com/hemocyte/limulus/issues/56)) ([90fa022](https://github.com/hemocyte/limulus/commit/90fa0226622673699d79017e7dbe2e6bae22e40c))

### Performance Improvements

* check long commands, lists and pipelines faster ([#57](https://github.com/hemocyte/limulus/issues/57)) ([0befe2a](https://github.com/hemocyte/limulus/commit/0befe2a8d9640ab4271281e805057ae83c4bd534))
* follow long values and `case` commands with less time and memory ([#58](https://github.com/hemocyte/limulus/issues/58)) ([c648323](https://github.com/hemocyte/limulus/commit/c648323b39046182ce6a9220ba8a06acc49d775e))

## [0.3.0](https://github.com/hemocyte/limulus/compare/v0.2.0...v0.3.0) (2027-01-01)
<!-- birgus: 82d7f95a5b9bb4091e708a66ec59c0dc8c9d7f55 -->

### ⚠ BREAKING CHANGES

* remove three functions of the shell package that nothing uses ([#48](https://github.com/hemocyte/limulus/issues/48)) ([f48b284](https://github.com/hemocyte/limulus/commit/f48b284f7b68568e82a642480617f798de7b97cb))

### Bug Fixes

* read short numbers in $'..' like ShellCheck ([#32](https://github.com/hemocyte/limulus/issues/32)) ([3f7dd0c](https://github.com/hemocyte/limulus/commit/3f7dd0c43c49e29214fbca0ba56a5a5adf8b2f21))
* skip here documents inside here documents like ShellCheck ([#33](https://github.com/hemocyte/limulus/issues/33)) ([869025f](https://github.com/hemocyte/limulus/commit/869025f56e7c2704b28be0255bd02a959fbee15c))
* find flags after a line break in echo and set like ShellCheck ([#34](https://github.com/hemocyte/limulus/issues/34)) ([84fa542](https://github.com/hemocyte/limulus/commit/84fa542323f2205b27d1a4ad8e5a9ecd4118c673))
* match sections of .editorconfig like ShellCheck ([#35](https://github.com/hemocyte/limulus/issues/35)) ([2209edc](https://github.com/hemocyte/limulus/commit/2209edce035bc2ec96fcc0cd5f609020a58e438d))
* correct the pages on config files, exit statuses and differences ([#41](https://github.com/hemocyte/limulus/issues/41)) ([89bc61d](https://github.com/hemocyte/limulus/commit/89bc61dd37007f8667f282482c19c39a56e08840))
* don't crash on functions that call each other thousands of levels deep ([#45](https://github.com/hemocyte/limulus/issues/45)) ([b2a6abb](https://github.com/hemocyte/limulus/commit/b2a6abbb7f64aa79682a8d1b5d7c639d13dea62c))
* keep the old version if the new one doesn't work, and try again after a stalled download ([#50](https://github.com/hemocyte/limulus/issues/50)) ([90bd6e0](https://github.com/hemocyte/limulus/commit/90bd6e016218d2099cdb183b7d4cd9108455675f))
* stop when the data flow takes too long, instead of giving wrong findings ([#46](https://github.com/hemocyte/limulus/issues/46)) ([3a2d171](https://github.com/hemocyte/limulus/commit/3a2d17130d59e48cdccc3d239fb2b42b1c7433a9))
* stop when sourced files have too much text together ([#47](https://github.com/hemocyte/limulus/issues/47)) ([82d7f95](https://github.com/hemocyte/limulus/commit/82d7f95a5b9bb4091e708a66ec59c0dc8c9d7f55))

### Performance Improvements

* check the largest scripts first ([#36](https://github.com/hemocyte/limulus/issues/36)) ([c2a6cec](https://github.com/hemocyte/limulus/commit/c2a6cecf43ad0757d62a21a4eaf2651e8164a05f))
* copy less text for names and JSON ([#37](https://github.com/hemocyte/limulus/issues/37)) ([d93f616](https://github.com/hemocyte/limulus/commit/d93f616dcd4cf77eb22b607a5d5efdc977cddbe3))
* check long lists and scripts with many functions faster ([#38](https://github.com/hemocyte/limulus/issues/38)) ([dd09188](https://github.com/hemocyte/limulus/commit/dd0918837fd5bc549a3943599eecd97c3db544ad))

## [0.2.0](https://github.com/hemocyte/limulus/compare/v0.1.4...v0.2.0) (2027-01-01)
<!-- birgus: 77463e2776b5fe4ce76f6935f2b15b8eab553c38 -->

### Features

* add the command update and an install script ([#28](https://github.com/hemocyte/limulus/issues/28)) ([77463e2](https://github.com/hemocyte/limulus/commit/77463e2776b5fe4ce76f6935f2b15b8eab553c38))

## [0.1.4](https://github.com/hemocyte/limulus/compare/v0.1.3...v0.1.4) (2026-12-31)
<!-- birgus: 9e9d5176a4c56f52ed70e84b23d6ea5a84d9b540 -->

### Bug Fixes

* complete the documentation on updates, CI and mistakes in config files ([#24](https://github.com/hemocyte/limulus/issues/24)) ([9e9d517](https://github.com/hemocyte/limulus/commit/9e9d5176a4c56f52ed70e84b23d6ea5a84d9b540))

## [0.1.3](https://github.com/hemocyte/limulus/compare/v0.1.2...v0.1.3) (2026-12-30)


### Bug Fixes

* say why a file can't be read like ShellCheck ([#13](https://github.com/hemocyte/limulus/issues/13)) ([a8e637a](https://github.com/hemocyte/limulus/commit/a8e637a4a135f3a4261263752ca076b8ed8b2aa6))

## [0.1.2](https://github.com/hemocyte/limulus/compare/v0.1.1...v0.1.2) (2026-12-29)


### Bug Fixes

* use the new address of the repository ([#7](https://github.com/hemocyte/limulus/issues/7)) ([696eb06](https://github.com/hemocyte/limulus/commit/696eb06e6e0bd72e6943e161d3684821961913b3))

## [0.1.1](https://github.com/mschieller/limulus/compare/v0.1.0...v0.1.1) (2026-12-26)


### Bug Fixes

* add the license notice for the data from Unicode ([#4](https://github.com/mschieller/limulus/issues/4)) ([be6c41b](https://github.com/mschieller/limulus/commit/be6c41b854e5e8f6be609d6bd28dc538003f40a3))


### Performance Improvements

* check commands with thousands of branches in a fraction of the time ([#5](https://github.com/mschieller/limulus/issues/5)) ([20d29cd](https://github.com/mschieller/limulus/commit/20d29cd22d4b96b00136ac0c4e9226e1a36e774f))

## 0.1.0 (2026-12-26)


### Features

* check shell scripts like ShellCheck 0.12.0 ([bf903e7](https://github.com/mschieller/limulus/commit/bf903e7c39fa019ada534c06f3cec7424d10b83a))


### Bug Fixes

* name file errors like ShellCheck on every platform ([#2](https://github.com/mschieller/limulus/issues/2)) ([d6091c1](https://github.com/mschieller/limulus/commit/d6091c1fd8c96f083ae8989e8b30edb1c64a13ee))
