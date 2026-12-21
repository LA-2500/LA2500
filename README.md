# LA2500

Alternative operating system for the **Akai MPC2500**, replacing the factory OS. Sequencer with four swing algorithms, graphic grid editor, sampling at selectable rate and bit depth, drop-sample pitch engine, ADSR envelopes, zone and loop editing, time stretch, live and printed effects.

<p align="center"><img src="docs/img/tour.gif" alt="A tour of the LA2500 screens" width="480"></p>

> **Disclaimer.** Third-party software, not made, tested or supported by Akai Professional. Writing flash memory always carries a risk; in the worst case the unit does not start and needs service. No warranty of any kind, no liability for damage or loss of data. Installation is entirely at your own risk. Make and test the recovery card first.

## Download

| | |
|---|---|
| **[⬇ OS Patcher v2.3 (HTML)](../../releases/latest/download/LA2500-OS-Patcher.html)** | Makes the two OS files from the factory OS 1.24 file, in the browser |
| **[⬇ Quick Start (PDF)](../../releases/latest/download/LA2500-Quick-Start.pdf)** | Backup, installation, recovery, 2 pages |
| **[⬇ Operator's Manual v2.3 (PDF)](../../releases/latest/download/LA2500-Manual-v2.3.pdf)** | Full reference |

No Akai firmware is distributed here. The factory file `MPC2500.BIN` (OS 1.24, 784,916 bytes) is required.

## Try it in the emulator

Suggestion: test LA2500 in the **[MPC2500 Emulator](https://github.com/keebz/mpc2500-emulator)** before installing it on hardware. It is an independent, experimental project for macOS and Linux and contains no firmware. Flash the patched `MPC2500.BIN` in the emulator and put `LA.BIN` in the root of its card.

## Install

1. **Back up.** Save everything in memory to a card; copy the cards to a computer.
2. **Recovery card.** CF card of 2 GB or less, FAT16, with the **factory** `MPC2500.BIN` in the root. Test it: hold **WINDOW** at power-on; `MPC2500 OS UPDATE` with `File:MPC2500.BIN` must appear. Switch off without pressing DO IT.
3. **Patch.** Open `LA2500-OS-Patcher.html`, drop the factory file on it, save `MPC2500.BIN` and `LA.BIN`. Processing is local.
4. **Copy** both files to the root of the working card (FAT16 or FAT32).
5. **Install.** MODE + Pad 2, select `MPC2500` (776KB), F6, F5. Do not switch off until `Completed` appears; then switch off and on.
6. **Leave `LA.BIN` on the card.** It is read at every power-on. Without it most LA2500 pages are absent.

> **Do not rename the .BIN files.** The unit accepts only the names `MPC2500.BIN` and `LA.BIN`. A browser may save a second copy as `MPC2500 (1).BIN`: restore the exact name. The factory file has the same name; keep it in a separate folder.

**Recovery, or return to the factory OS:** insert the recovery card, hold WINDOW at power-on, press F6.

## Modified OS instead of a new one

LA2500 modifies the factory OS 1.24 image; it is not written from scratch. This was decided for stability and to reduce the risk of an unusable unit:

- The boot block (first 64 KB) is byte-identical to the factory file and is not written by the updater. It contains the recovery function, which works without a functioning OS.
- Flash, CF card, USB, MIDI, converter and panel drivers are the factory ones.
- The sequencer core and file formats are unchanged; factory files load and save.
- Only the standard OS area of flash memory is used. Reinstalling the factory file restores it completely.

The risk is lower, not zero. The disclaimer applies.

## Specifications

| | |
|---|---|
| Sequencer | 96 PPQN, 64 tracks; Grid Edit, Step Edit, Song Mode; sequence length with event duplication |
| Swing | 50–75 % on 1/8, 1/16 and 1/32; four types: MPC3000 (nearest tick, swing-aware step selection), MPC60 (delay table measured from grooves), MPC2000 (rounds down), SP-1200 (six positions); applied in recording, Note Repeat, step keys, existing notes and Grid Edit |
| Sampling | 44.1 kHz converters; conversion to 80 rates from 7.00 to 44.10 kHz and 4, 8, 12 or 16 bits; windowed-sinc anti-aliasing filter at 0.45 × target rate, switchable; normalize before quantisation; input pitch 0 to +24 semitones |
| Pitch engine | Drop-sample (no interpolation); −72 to +36 semitones; sample-exact loops |
| Audio Track | Takes in time with the sequence, 1, 2 or 4 passes, placed on a pad with its note |
| Editing | Trim, loop search, crossfade; up to 64 zones by pads, MIDI keys or transients; tempo and pitch shift, ±12 semitones; time stretch |
| Programs | Four layers; ADSR for amplitude and filter; two filters including a four-pole low-pass; LFO; mono, legato, portamento |
| Effects | Two sends: reverbs, delays, modulation, distortion, vinyl simulation, isolator, plus the factory effects; master EQ and compressor; effects printed to pads; recording through an effect |
| Control | Q-Link assignment to pads or tracks; number entry on all pages; transport from every page |
| Files | Load and Save with folders; Delete / Rename page for files and folders |
| Memory | 16 MB or expanded |

Swing tables, signal path and pitch engine are documented in the manual, chapters 5, 8 and 9.

## Screens

<table>
<tr>
<td align="center"><img src="docs/img/playing.png" width="260" alt="Main page"><br><sub>Main page</sub></td>
<td align="center"><img src="docs/img/swing.png" width="260" alt="Timing Correct and swing"><br><sub>Timing Correct and swing</sub></td>
<td align="center"><img src="docs/img/grid_edit.png" width="260" alt="Grid Edit"><br><sub>Grid Edit</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/step_edit.png" width="260" alt="Step Edit"><br><sub>Step Edit</sub></td>
<td align="center"><img src="docs/img/seq_length.png" width="260" alt="Sequence Length"><br><sub>Sequence Length</sub></td>
<td align="center"><img src="docs/img/copy_events.png" width="260" alt="Copy Events"><br><sub>Copy Events</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/song.png" width="260" alt="Song Mode"><br><sub>Song Mode</sub></td>
<td align="center"><img src="docs/img/track_mute.png" width="260" alt="Track Mute"><br><sub>Track Mute</sub></td>
<td align="center"><img src="docs/img/click.png" width="260" alt="Click / Metronome"><br><sub>Click / Metronome</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/sample_assign.png" width="260" alt="Program: four layers"><br><sub>Program: four layers</sub></td>
<td align="center"><img src="docs/img/amp_env.png" width="260" alt="Amplitude envelope"><br><sub>Amplitude envelope</sub></td>
<td align="center"><img src="docs/img/filter_env.png" width="260" alt="Filter envelope"><br><sub>Filter envelope</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/params.png" width="260" alt="Pad parameters"><br><sub>Pad parameters</sub></td>
<td align="center"><img src="docs/img/filter1.png" width="260" alt="Filter"><br><sub>Filter</sub></td>
<td align="center"><img src="docs/img/lfo.png" width="260" alt="LFO"><br><sub>LFO</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/record.png" width="260" alt="Sample New Sound"><br><sub>Sample New Sound</sub></td>
<td align="center"><img src="docs/img/rec_options.png" width="260" alt="Recording options"><br><sub>Recording options</sub></td>
<td align="center"><img src="docs/img/audio_track.png" width="260" alt="Audio Track"><br><sub>Audio Track</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/converted.png" width="260" alt="Convert Sample"><br><sub>Convert Sample</sub></td>
<td align="center"><img src="docs/img/trim.png" width="260" alt="Trim"><br><sub>Trim</sub></td>
<td align="center"><img src="docs/img/loop.png" width="260" alt="Loop"><br><sub>Loop</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/zones.png" width="260" alt="Zone Assign: TRANSIENT"><br><sub>Zone Assign: TRANSIENT</sub></td>
<td align="center"><img src="docs/img/pshift.png" width="260" alt="P.Shift: tempo and pitch"><br><sub>P.Shift: tempo and pitch</sub></td>
<td align="center"><img src="docs/img/timestretch.png" width="260" alt="Time Stretch"><br><sub>Time Stretch</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/fx_list.png" width="260" alt="Effect list"><br><sub>Effect list</sub></td>
<td align="center"><img src="docs/img/fx_values.png" width="260" alt="Reverb parameters"><br><sub>Reverb parameters</sub></td>
<td align="center"><img src="docs/img/vinyl.png" width="260" alt="Vinyl Sim"><br><sub>Vinyl Sim</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/print_fx.png" width="260" alt="Print Effects"><br><sub>Print Effects</sub></td>
<td align="center"><img src="docs/img/master.png" width="260" alt="Master effects"><br><sub>Master effects</sub></td>
<td align="center"><img src="docs/img/input_thru.png" width="260" alt="Input Thru"><br><sub>Input Thru</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/track_mixer.png" width="260" alt="Track Mixer"><br><sub>Track Mixer</sub></td>
<td align="center"><img src="docs/img/pad_mixer.png" width="260" alt="Pad Mixer"><br><sub>Pad Mixer</sub></td>
<td align="center"><img src="docs/img/fx_mixer.png" width="260" alt="Effects Mixer"><br><sub>Effects Mixer</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/levels.png" width="260" alt="16 Levels"><br><sub>16 Levels</sub></td>
<td align="center"><img src="docs/img/qlink.png" width="260" alt="Q-Link Assign"><br><sub>Q-Link Assign</sub></td>
<td align="center"><img src="docs/img/note_assign.png" width="260" alt="Pads to MIDI notes"><br><sub>Pads to MIDI notes</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/img/load.png" width="260" alt="Load"><br><sub>Load</sub></td>
<td align="center"><img src="docs/img/save.png" width="260" alt="Save"><br><sub>Save</sub></td>
<td align="center"><img src="docs/img/delete_rename.png" width="260" alt="Delete / Rename"><br><sub>Delete / Rename</sub></td>
</tr>
</table>

## Verification status

Development testing was done mainly in emulation. Not yet confirmed on hardware: VINYL SIM as a master effect (changed in v2.3), the Delete / Rename page (new in v2.1), digital input over long sessions, CPU load with many voices and effects. Not yet tested with a complete save and reload: Q-Link, track effect and master effect data in `.ALL` files. Keep copies of important projects.

## Repository

| | |
|---|---|
| `LA2500-OS-Patcher.html` | Patcher, release build |
| `tools/build_patcher.py`, `tools/patcher.template.html` | Patcher generator. Output files are encoded as copies from the user's factory file plus LA2500 data |
| `docs/manual/manual.html`, `docs/quickstart.html`, `tools/build_docs.py` | Manual and Quick Start sources, PDF build |
| `docs/img`, `tools/shots.py` | Screens |

SHA-256 of the output files: `MPC2500.BIN` `6ce425ca50927264996557eca9005d18e426ecc5f89d35a183b2dcc713481d5f`, `LA.BIN` `d29c3a8a50cef91a703d545552b33228a8811e99ae823f7c477b7c700ff6bbd0`.

## Contact

Lanny C (LA). Questions and error reports: doctorbnetwork@gmail.com

Video: [youtube.com/@DoctorbNetwork](https://www.youtube.com/@DoctorbNetwork)

Akai and MPC are trademarks of their owner. This project is not affiliated with or endorsed by Akai Professional.
