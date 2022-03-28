# MIT License
#
# Copyright (c) 2021,2022 Robert Grupp
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import subprocess as sp

proj_range = range(39,70)

print('Converting DICOM...')
for i in proj_range:
    print('  proj. {}'.format(i))

    convert_cmd = 'xreg-convert-dicom-radiograph --no-bayview-check sawbones/fluoro/dicom/{0}_1 {0}_1_pd.h5 sawbones_2d_landmarks/{0}_1.fcsv'.format(i)
    print('    {}'.format(convert_cmd))
    sp.check_call(convert_cmd, shell=True)

print('Running single-view registrations...')
for i in proj_range:
    print('  proj. {}'.format(i))
    regi_cmd = 'xreg-hip-surg-pelvis-single-view-regi-2d-3d -s saw_bone_00_FC18_crop-label.nii.gz saw_bone_00_FC18_crop.nii.gz ct_lands.fcsv {0}_1_pd.h5 regi_{0}.h5 regi_debug_{0}.h5'.format(i)
    print('    {}'.format(regi_cmd))
    sp.check_call(regi_cmd, shell=True)

    print('    creating debug movies...')
    movie_cmd = 'xreg-regi2d3d-replay --flip-rows --flip-cols --proj-ds 0.5 --video-fps 10 regi_debug_{0}.h5 edges_{0} mov_{0} --boundary-edge-thresh-hu -800'.format(i)
    print('    {}'.format(movie_cmd))
    sp.check_call(movie_cmd, shell=True)

print('Concatenating HDF5 proj. files into one...')
cat_cmd = 'xreg-proj-cat {} all_pd.h5'.format(' '.join('{}_1_pd.h5'.format(i) for i in proj_range))
print('  {}'.format(cat_cmd))
sp.check_call(cat_cmd, shell=True)

print('Using sawbones as world frame...')
fid_as_world_cmd = 'xreg-proj-make-fiducial-world all_pd.h5 {}'.format(' '.join(['regi_{}.h5'.format(i) for i in proj_range]))
print('  {}'.format(fid_as_world_cmd))
sp.check_call(fid_as_world_cmd, shell=True)

print('Processing complete')
