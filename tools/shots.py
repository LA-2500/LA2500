#!/usr/bin/env python3
"""LCD frame dumps (240 x 64, 1 bit, 1920 bytes) -> docs/img/*.png and tour.gif.
usage: shots.py DUMP_DIR_ROOT      (needs Pillow)"""
import sys
from pathlib import Path
from PIL import Image
R = Path(sys.argv[1]); OUT = Path(__file__).resolve().parent.parent / 'docs/img'
INK, PAPER, EDGE = (20, 28, 52), (214, 226, 236), (38, 40, 44)
MAP = '''main=o2/a_main playing=o3/a_playing timing_correct=o2/a_tc swing=o3/a_tc66 click=o2/a_click grid_edit=o2/a_grid step_edit=o3/a_step
seq_length=o2/a_seqlen copy_events=o1/d_p13 copy_bars=o3/i_bars track_order=o3/i_trmove song=o3/g_song track_mute=o3/a_mute
sample_assign=o1/b_p7 amp_env=o3/c_envd amp_env_piano=o3/c_enva amp_env_default=o2/b_env1 filter_env=o3/b_envc params=o3/c_par filter1=o3/b_filt lfo=o2/b_lfo
record=o2/d_rec rec_options=o5/c_opt audio_track=o2/d_at convert=o2/d_conv2 converted=o4/f_c1
trim=o3/d_trim loop=o3/d_loopon mark=o3/d_mark pshift=o4/b_p3 pshift_caution=o4/b_p1 zones=o4/a_z1 zones_make=o4/a_z2 zones_pad=o3/e_zone timestretch=o3/e_ts
track_mixer=o3/a_tmix pad_mixer=o2/f_pmix fx_mixer=o4/g_fxm input_thru=o3/i_thru levels=o3/h_lev qlink=o3/g_qb
effects=o1/d_p12 fx1=o4/c_f1 fx_list=o3/f_list2 fx_list2=o4/d_l1 fx_values=o4/c_f3 vinyl=o4/d_l3 chorus=o4/g_g2 print_fx=o4/f_e1 printed=o4/f_e3 master=o3/h_mast
load=o3/i_load load_folder=k/k_b delete_rename=z/r_dr delete_caution=z/r_dc save=o4/g_sv midi=o1/c_p9 sync=o3/i_sync note_assign=o3/i_note pad_sens=o3/i_pad global=o1/c_p10 other=o2/f_other autoload=o2/f_sett
title=y/r_t7 os_update=inst/c4_b os_done=inst/c4_d os_select=inst/c4_a boot_update=inst/bu_a'''


def frame(p, s=3, b=12):
    v = p.read_bytes()[:1920]
    m = Image.frombytes('1', (240, 64), v).convert('L').resize((240 * s, 64 * s), Image.NEAREST)
    im = Image.new('RGB', (240 * s + 2 * b, 64 * s + 2 * b), EDGE)
    im.paste(PAPER, (b // 2, b // 2, im.width - b // 2, im.height - b // 2))
    im.paste(Image.composite(Image.new('RGB', m.size, INK), Image.new('RGB', m.size, PAPER), m), (b, b))
    return im


OUT.mkdir(parents=True, exist_ok=True); A = {}
for kv in MAP.split():
    n, f = kv.split('='); A[n] = frame(R / (f + '.bin')); A[n].quantize(8).save(OUT / (n + '.png'), optimize=True)
tour = 'title main playing swing grid_edit sample_assign amp_env filter_env record trim zones loop pshift timestretch fx_list fx_values master track_mixer qlink load'.split()
g = [A[n].quantize(8) for n in tour]
g[0].save(OUT / 'tour.gif', save_all=True, append_images=g[1:], duration=1600, loop=0)
print(len(A), 'images')
