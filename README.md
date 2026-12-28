# fes-c64

The Commodore 64 core family for [FES](https://github.com/fes-system/fes): one
core, `fes.c64`, whose Model setting picks the C64 (PAL, NTSC, early NTSC or
PAL-N) or the C64C (PAL or NTSC), with its 1541 drive and expansion cards.
[The core's README](cores/fes-c64/README.md) describes the machine.

| Directory | Contents |
| --- | --- |
| `cores/fes-c64` | The machine, its tests, FES Open C64 (`openrom`) and its open-source toolchain build |
| `boards/de25nano/c64` | The DE25-Nano layer and its HDMI+PR shell persona |
| `boards/de25nano/producers` | The DE25 package producer |
| `scripts`, `tests` | Build, simulation and test scripts |
| `fes` | What fes needs to build and test this family (`core.toml`, `core.mk`, `firmware.toml`, `options.json`) |

This is a native core family repository, cut from fes-system/fes with its
history. Its layout, its `fes/core.toml` contract and how fes builds it are
described in
[native core family repositories](https://github.com/fes-system/fes/blob/main/docs/native-core-repos.md).

No Commodore ROM is part of this repository or a package: the kit links the
selected firmware in when a core is downloaded. FES Open C64, built here, is
the free replacement.

Licence: GPL-3.0-or-later, the same as fes ([LICENSE](LICENSE)). The
reSID-derived SID model and the VICE-derived CIA are GPL-2.0-or-later
([SID](cores/fes-c64/rtl/c64_sid.COPYING), [CIA](cores/fes-c64/rtl/c64_cia.COPYING)),
and FES Open C64's licences are in [its folder](cores/fes-c64/openrom).
