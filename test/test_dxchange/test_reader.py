#!/usr/bin/env python
# -*- coding: utf-8 -*-

# #########################################################################
# Copyright (c) 2015, UChicago Argonne, LLC. All rights reserved.         #
#                                                                         #
# Copyright 2015. UChicago Argonne, LLC. This software was produced       #
# under U.S. Government contract DE-AC02-06CH11357 for Argonne National   #
# Laboratory (ANL), which is operated by UChicago Argonne, LLC for the    #
# U.S. Department of Energy. The U.S. Government has rights to use,       #
# reproduce, and distribute this software.  NEITHER THE GOVERNMENT NOR    #
# UChicago Argonne, LLC MAKES ANY WARRANTY, EXPRESS OR IMPLIED, OR        #
# ASSUMES ANY LIABILITY FOR THE USE OF THIS SOFTWARE.  If software is     #
# modified to produce derivative works, such modified software should     #
# be clearly marked, so as not to confuse it with the version available   #
# from ANL.                                                               #
#                                                                         #
# Additionally, redistribution and use in source and binary forms, with   #
# or without modification, are permitted provided that the following      #
# conditions are met:                                                     #
#                                                                         #
#     * Redistributions of source code must retain the above copyright    #
#       notice, this list of conditions and the following disclaimer.     #
#                                                                         #
#     * Redistributions in binary form must reproduce the above copyright #
#       notice, this list of conditions and the following disclaimer in   #
#       the documentation and/or other materials provided with the        #
#       distribution.                                                     #
#                                                                         #
#     * Neither the name of UChicago Argonne, LLC, Argonne National       #
#       Laboratory, ANL, the U.S. Government, nor the names of its        #
#       contributors may be used to endorse or promote products derived   #
#       from this software without specific prior written permission.     #
#                                                                         #
# THIS SOFTWARE IS PROVIDED BY UChicago Argonne, LLC AND CONTRIBUTORS     #
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT       #
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS       #
# FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL UChicago     #
# Argonne, LLC OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,        #
# INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,    #
# BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;        #
# LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER        #
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT      #
# LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN       #
# ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE         #
# POSSIBILITY OF SUCH DAMAGE.                                             #
# #########################################################################

from __future__ import (absolute_import, division, print_function,
                        unicode_literals)

import unittest
from dxchange import reader
import numpy as np
from numpy.testing import assert_equal
import os
import tempfile
import h5py

TEST_DIR = os.path.dirname(os.path.dirname(__file__))


class read_files_test_case(unittest.TestCase):
    def test_read_xrm_reads_an_xrm_file(self):
        print(TEST_DIR)
        image_data, metadata = reader.read_xrm(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"), [1, 2])
        np.testing.assert_(image_data is not False)
        np.testing.assert_(metadata is not False)

    def test_read_txrm_reads_a_txrm_file(self):
        image_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"))
        np.testing.assert_(image_data is not False)
        np.testing.assert_(metadata is not False)

    def test_read_txrm_gets_metadata(self):
        image_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"))
        np.testing.assert_(metadata["thetas"] is not False)
        np.testing.assert_(metadata["x_positions"] is not False)
        np.testing.assert_(metadata["y_positions"] is not False)

    def test_read_txrm_uses_slice_data(self):
        image_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"), (5, 128, 54))
        self.assertEqual(image_data.shape, (5, 128, 54))

    def test_read_txrm_works_on_a_list_of_slice_data(self):
        image_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"), [1, 2])
        self.assertEqual(image_data.shape, (1, 2, 256))

    def test_read_xrm_stack_reads_multiple_xrms(self):
        image_data, metadata = reader.read_xrm_stack(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"), [0, 1])
        np.testing.assert_(image_data is not False)
        np.testing.assert_(metadata is not False)

    # def test_read_hdf5():
    #     file_data = reader.read_hdf5("test/test_data/reader.h5", [1,2])
    #     np.testing.assert_(file_data is not False)

    def test_read_xrm_gets_theta(self):
        array_data, metadata = reader.read_xrm(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"))
        np.testing.assert_allclose(metadata["thetas"], np.deg2rad([-0.06]))

    def test_read_xrm_gets_x_position(self):
        array_data, metadata = reader.read_xrm(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"))
        self.assertEqual(metadata["x_positions"], [715.3599853515625])

    def test_read_xrm_gets_y_position(self):
        array_data, metadata = reader.read_xrm(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"))
        self.assertEqual(metadata["y_positions"], [-3761.9892578125])

    # def test_read_xrm_handles_ref_image():
    #     array_data, theta = reader.read_xrm(
    #         "test/test_data/test_flat.xrm", [1, 2])
    # Need a good flat ref test image

    def test_read_xrm_returns_properly_sliced_np_array_x_slice(self):
        image_data, metadata = reader.read_xrm(
            os.path.join(
                TEST_DIR,
                "test_data/test_chip00.xrm",
            ),
            ((0, 256), ),
        )
        self.assertEqual(
            image_data.shape,
            (256, 512, ),
        )

    def test_read_xrm_returns_properly_sliced_np_array_y_x_slice(self):
        image_data, metadata = reader.read_xrm(
            os.path.join(
                TEST_DIR,
                "test_data/test_chip00.xrm",
            ),
            ((0, 256), (384, 512), ),
        )
        self.assertEqual(
            image_data.shape,
            (256, 128, ),
        )

    def test_read_xrm_stack_gets_theta_set(self):
        image_data, metadata = reader.read_xrm_stack(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"), [0, 1])
        np.testing.assert_allclose(
            metadata["thetas"],
            np.deg2rad([-0.06, -0.06]),
        )

    def test_read_xrm_stack_gets_x_position_set(self):
        image_data, metadata = reader.read_xrm_stack(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"), [0, 1])
        self.assertEqual(
            metadata["x_positions"],
            [
                715.3599853515625,
                715.3599853515625,
            ]
        )

    def test_read_xrm_stack_gets_y_position_set(self):
        image_data, metadata = reader.read_xrm_stack(
            os.path.join(TEST_DIR, "test_data/test_chip00.xrm"), [0, 1])
        self.assertEqual(
            metadata["y_positions"],
            [
                -3761.9892578125,
                -3761.9892578125,
            ]
        )

    def test_read_txrm_gets_theta_set(self):
        array_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"))
        np.testing.assert_allclose(
            metadata["thetas"],
            np.deg2rad([
                -45.018001556396484,
                -30.01412582397461,
                -15.01412582397461,
                -0.014125000685453415,
                14.985876083374023,
                29.985876083374023,
                44.985877990722656,
            ]),
            rtol=1e-6,
        )

    def test_read_txrm_gets_x_position_set(self):
        array_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"))
        self.assertEqual(
            metadata["x_positions"],
            [
                1019.4400024414062,
                1019.4400024414062,
                1019.4599609375,
                1019.4400024414062,
                1019.4599609375,
                1019.4599609375,
                1019.4599609375,
            ]
        )

    def test_read_txrm_gets_y_position_set(self):
        array_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR, "test_data/txrm_test_chip_tomo.txrm"))
        self.assertEqual(
            metadata["y_positions"],
            [
                -3965.869384765625,
                -3965.889404296875,
                -3965.889404296875,
                -3965.889404296875,
                -3965.869384765625,
                -3965.869384765625,
                -3965.869384765625,
            ]
        )

    def test_read_txrm_returns_properly_sliced_np_array_x_slice(self):
        array_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR,
                "test_data/txrm_test_chip_tomo.txrm"
            ),
            ((0, 5), ),
        )
        self.assertEqual(
            array_data.shape,
            (5, 256, 256, )
        )

    def test_read_txrm_returns_properly_sliced_np_array_y_x_slice(self):
        array_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR,
                "test_data/txrm_test_chip_tomo.txrm"
            ),
            ((0, 5), (0, 128), ),
        )
        self.assertEqual(
            array_data.shape,
            (5, 128, 256, )
        )

    def test_read_txrm_returns_properly_sliced_np_array_z_y_x_slice(self):
        array_data, metadata = reader.read_txrm(
            os.path.join(
                TEST_DIR,
                "test_data/txrm_test_chip_tomo.txrm"
            ),
            ((0, 5), (0, 128), (59, 177), ),
        )
        self.assertEqual(
            array_data.shape,
            (5, 128, 118, )
        )

    def test_slice_array_does_not_slice_when_not_given_a_slice_range(self):
        test_array = [1, 2, 3]
        test_array = reader._slice_array(test_array, None)
        self.assertEqual(test_array, [1, 2, 3])

    def test_slice_array_slices_when_given_a_slice_range(self):
        test_array = reader._slice_array(
            np.array([[1, 2, 3], [1, 2, 3]]), [1, 2])
        np.testing.assert_equal(test_array, np.array([[1, 2]]))


class shape_after_slice_test_case(unittest.TestCase):
    def test_it_should_return_shape_of_array_if_passed_none(self):
        shape = reader._shape_after_slice((2, 2), None)
        self.assertEqual((2, 2), shape)


class list_file_stack_test_case(unittest.TestCase):
    def test_list_file_stack_one_digit(self):
        file_stack = reader._list_file_stack("path/image_0.xrm", [1, 2])
        self.assertEqual(
            file_stack, ["path/image_1.xrm", "path/image_2.xrm"])

    def test_list_file_stack_five_digits(self):
        file_stack = reader._list_file_stack(
            "path/image_00000.xrm", [1, 2])
        self.assertEqual(
            file_stack,
            ["path/image_00001.xrm", "path/image_00002.xrm"])

    def test_list_file_stack_ten_digits(self):
        file_stack = reader._list_file_stack(
            "path/image_0000000000.xrm", [1, 2])
        self.assertEqual(
            file_stack,
            ["path/image_0000000001.xrm", "path/image_0000000002.xrm"])

    def test_list_file_stack_underscore_split_digits(self):
        file_stack = reader._list_file_stack(
            "path/image_00000_00000.xrm", [1, 2])
        self.assertEqual(
            file_stack,
            ["path/image_00000_00001.xrm", "path/image_00000_00002.xrm"])

    def test_list_file_stack_long_path(self):
        file_stack = reader._list_file_stack(
            "someFile/otherFile/image_0.xrm", [1, 2])
        self.assertEqual(
            file_stack,
            ["someFile/otherFile/image_1.xrm", "someFile/otherFile/image_2.xrm"])

class read_tiff_files_test_case(unittest.TestCase):
    def test_simple_read_tiff(self):
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_0001.tiff"))

        self.assertEqual(array_data.shape, (9, 8))
        np.testing.assert_equal(array_data[0], [0, 1, 2, 3, 4, 5, 6, 7])
        np.testing.assert_equal(array_data[:,0], [0, 8, 16, 24, 32, 40, 48, 56, 64])

    def test_read_tiff_slice(self):
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_0001.tiff"),
                                      slc=((0, 5, 1),(6, 0, -1)))
        self.assertEqual(array_data.shape, (5, 6))
        np.testing.assert_equal(array_data[0], [6, 5, 4, 3, 2, 1])
        np.testing.assert_equal(array_data[:, 0], [6, 14, 22, 30, 38])

    def test_read_tiff_rotate_90_shape(self):
        # 90 deg on a non-square input preserves shape via the cv2/scipy
        # backend (np.rot90 fastpath is gated on square inputs).
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_f32_0001.tiff"),
                                      angle=90)
        self.assertEqual(array_data.shape, (9, 8))

    def test_read_tiff_rotate_180_is_flip(self):
        # 180 deg must equal np.flip on both axes regardless of backend
        # (both square -> rot90 fastpath, and non-square -> cv2/scipy).
        original = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_f32_0001.tiff"))
        rotated = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_f32_0001.tiff"),
                                   angle=180)
        self.assertEqual(rotated.shape, original.shape)
        np.testing.assert_allclose(rotated, np.flip(original), atol=1e-4)

    @unittest.skipUnless(reader.cv2 is None, "scipy-specific interpolation values")
    def test_read_tiff_rotate_90_scipy_values(self):
        # Regression test pinning scipy.ndimage.rotate's interpolation output
        # when OpenCV is not installed.
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_f32_0001.tiff"),
                                      angle=90)
        self.assertEqual(array_data.shape, (9, 8))
        np.testing.assert_equal(array_data[0], [0, 0, 0, 0, 0, 0, 0, 0])
        np.testing.assert_allclose(array_data[1],
                                         [9.390409, 18.998657, 26.565668, 34.689377, 42.62752, 50.751236, 58.318245, 67.92649],
                                         rtol=1e-6)
        np.testing.assert_allclose(array_data[:, 0],
                                         [0., 9.390409, 8.189705, 7.242522, 6.231959, 5.221395, 4.274212, 3.073508, 0.],
                                         rtol=1e-6)

    @unittest.skipUnless(reader.cv2 is None, "scipy-specific interpolation values")
    def test_read_tiff_rotate_45_scipy_values(self):
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_f32_0001.tiff"),
                                      angle=45)
        self.assertEqual(array_data.shape, (9, 8))
        np.testing.assert_allclose(array_data[0], [0., 0., 5.406065, 12.034752, 19.378887, 0., 0., 0.],
                                         rtol=1e-6)
        np.testing.assert_allclose(array_data[:, 0],
                                      [0.,  0., 2.590548, 7.822704, 13.562099, 17.923655, 0.,  0., 0.],
                                         rtol=1e-6)

    def test_read_tiff_mblur1(self):
        # Note mblur only works with float 32 data
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_spots_0001.tiff"),
                                      mblur=1)

        self.assertEqual(array_data.shape, (10, 10))
        np.testing.assert_equal(array_data[0], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
        np.testing.assert_equal(array_data[2, 3], 25)
        np.testing.assert_equal(array_data[5:7, 6:8], [[26, 26], [26, 26]])

    def test_read_tiff_mblur3(self):
        array_data = reader.read_tiff(os.path.join(TEST_DIR, "test_data/test_spots_0001.tiff"),
                                      mblur=3)

        self.assertEqual(array_data.shape, (10, 10))
        np.testing.assert_equal(array_data[0], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
        np.testing.assert_equal(array_data[2, 3], 3)
        np.testing.assert_equal(array_data[5:7, 6:8], [[7, 8], [7, 8]])


class check_read_error_handling_test_case(unittest.TestCase):
    def test_check_read_rejects_non_string(self):
        with self.assertRaises(TypeError):
            reader._check_read(42)

    def test_read_tiff_raises_FileNotFoundError_on_missing_file(self):
        missing = os.path.join(TEST_DIR, "test_data/does_not_exist.tiff")
        with self.assertRaises(FileNotFoundError) as cm:
            reader.read_tiff(missing)
        # errno and filename should be populated (not None), so callers
        # following the standard pattern `except FileNotFoundError as e:
        # handle(e.filename)` can recover the path.
        self.assertIsNotNone(cm.exception.errno)
        self.assertIsNotNone(cm.exception.filename)

    def test_read_tiff_surfaces_real_error_on_corrupt_file(self):
        import tempfile
        tmp = tempfile.NamedTemporaryFile(suffix='.tiff', delete=False)
        try:
            tmp.write(b'not a real tiff')
            tmp.close()
            # Any exception other than FileNotFoundError is fine - the
            # point is that we don't mislabel this as "No such file".
            with self.assertRaises(Exception) as cm:
                reader.read_tiff(tmp.name)
            self.assertNotIsInstance(cm.exception, FileNotFoundError)
        finally:
            os.unlink(tmp.name)


class hdf_metadata_synthetic_test_case(unittest.TestCase):
    """Exercise read_hdf_meta / create_standard_meta against a minimal
    hand-built HDF5 file. Each test targets one specific code path in
    Hdf5MetadataReader so a future refactor that breaks that branch
    fails with a named test rather than a cryptic assertion."""

    def setUp(self):
        self.tmpfile = tempfile.NamedTemporaryFile(suffix='.h5', delete=False)
        self.tmpfile.close()
        with h5py.File(self.tmpfile.name, 'w') as f:
            # Scalar float with units — the common dx-schema shape
            ds = f.create_dataset('/measurement/instrument/monochromator/energy',
                                  data=np.array([30.0], dtype=np.float64))
            ds.attrs['units'] = np.bytes_('keV')

            # Non-ASCII units (μm = U+03BC) — tests UTF-8 decode path
            ds = f.create_dataset('/measurement/instrument/detection_system/objective/resolution',
                                  data=np.array([1.5], dtype=np.float64))
            ds.attrs['units'] = np.bytes_('\u03bcm'.encode('utf-8'))

            # Scalar int, no units
            f.create_dataset('/measurement/sample_motor_stack/setup/x',
                             data=np.array([0], dtype=np.int32))

            # Sample-detector distance — the fourth dx-standard field.
            # NB: create_standard_meta wraps all 4 lookups in one try/except,
            # so if any single path is missing, NONE of the fields are
            # populated. Keeping all four here so the standard-meta test
            # actually exercises each field.
            ds = f.create_dataset('/measurement/instrument/detector_motor_stack/setup/z',
                                  data=np.array([180.0], dtype=np.float64))
            ds.attrs['units'] = np.bytes_('mm')

            # Variable-length string (h5py.string_dtype), the shape the real
            # dx acquisition system writes. Reads back as bare bytes → goes
            # through the AttributeError branch which decodes to utf-8 str.
            vlen_str = h5py.string_dtype(encoding='utf-8')
            f.create_dataset('/measurement/sample/experimenter/name',
                             data='Anonymous', dtype=vlen_str)

            # NaN sensor reading — several appear in real APS 2-BM files
            f.create_dataset('/measurement/sample/environment/eurotherm1/thermocouple',
                             data=np.array([float('nan')], dtype=np.float32))

            # Nested path under /process/, same vlen-string shape
            f.create_dataset('/process/acquisition/end_date',
                             data='2026-11-03T12:29:53-0600', dtype=vlen_str)

            # Dataset under excluded /exchange/ — must NOT appear in output
            f.create_dataset('/exchange/data',
                             data=np.zeros((2, 2), dtype=np.uint16))

            # Dataset under excluded /defaults/ — must NOT appear in output
            f.create_dataset('/defaults/anything', data=np.array([1]))

    def tearDown(self):
        # guard: if setUp raised before self.tmpfile was bound, don't mask
        # the original traceback with a secondary AttributeError here.
        tmp = getattr(self, 'tmpfile', None)
        if tmp is not None and os.path.exists(tmp.name):
            os.unlink(tmp.name)

    def test_read_hdf_meta_returns_dict_of_value_units_pairs(self):
        meta = reader.read_hdf_meta(self.tmpfile.name)
        value, units = meta['/measurement/instrument/monochromator/energy']
        self.assertEqual(float(value), 30.0)
        self.assertEqual(units, 'keV')

    def test_read_hdf_meta_handles_nonascii_units(self):
        meta = reader.read_hdf_meta(self.tmpfile.name)
        _value, units = meta['/measurement/instrument/detection_system/objective/resolution']
        self.assertEqual(units, '\u03bcm')

    def test_read_hdf_meta_decodes_bytes_to_str(self):
        meta = reader.read_hdf_meta(self.tmpfile.name)
        value, _units = meta['/measurement/sample/experimenter/name']
        self.assertEqual(value, 'Anonymous')
        self.assertIsInstance(value, str)

    def test_read_hdf_meta_tolerates_nan_values(self):
        meta = reader.read_hdf_meta(self.tmpfile.name)
        value, _units = meta['/measurement/sample/environment/eurotherm1/thermocouple']
        self.assertTrue(np.isnan(float(value)))

    def test_read_hdf_meta_excludes_exchange_and_defaults_groups(self):
        meta = reader.read_hdf_meta(self.tmpfile.name)
        self.assertNotIn('/exchange/data', meta)
        self.assertNotIn('/defaults/anything', meta)

    def test_create_standard_meta_dx_extracts_known_paths(self):
        std = reader.create_standard_meta(self.tmpfile.name, file_format='dx')
        self.assertEqual(float(std['resolution'][0]), 1.5)
        self.assertEqual(std['resolution'][1], '\u03bcm')
        self.assertEqual(float(std['energy'][0]), 30.0)
        self.assertEqual(std['energy'][1], 'keV')
        self.assertEqual(float(std['sample_detector_distance'][0]), 180.0)
        self.assertEqual(std['sample_detector_distance'][1], 'mm')
        self.assertEqual(std['end_time'][0], '2026-11-03T12:29:53-0600')


# The real-world fixture is a sanitized metadata-only copy of an APS
# 2-BM scan (155 metadata entries, no projection / flat / dark / theta
# arrays, 1.7 MiB). It catches schema-shape regressions that the
# synthetic tests can't anticipate. Skipped gracefully if absent so a
# contributor who removed the fixture locally still gets a usable
# test run.
_APS_FIXTURE = os.path.join(TEST_DIR, "test_data/aps_2bm_meta_sample.h5")


@unittest.skipUnless(os.path.exists(_APS_FIXTURE),
                     "optional real-file fixture missing: %s" % _APS_FIXTURE)
class hdf_metadata_real_file_test_case(unittest.TestCase):
    """Regression coverage against a real sanitized APS 2-BM scan."""

    def test_read_hdf_meta_returns_expected_entry_count(self):
        meta = reader.read_hdf_meta(_APS_FIXTURE)
        self.assertEqual(len(meta), 155)

    def test_read_hdf_meta_schema_sentinels(self):
        """Spot-check a handful of representative paths across the tree."""
        meta = reader.read_hdf_meta(_APS_FIXTURE)
        for path in [
            '/measurement/instrument/monochromator/energy',
            '/measurement/instrument/detection_system/objective/resolution',
            '/measurement/instrument/detector/serial_number',
            '/process/acquisition/rotation/num_angles',
            '/process/acquisition/end_date',
        ]:
            self.assertIn(path, meta, "missing %s" % path)

    def test_read_hdf_meta_handles_nan_and_nonascii_without_error(self):
        """The fixture includes NaN sensor readings plus 'μm' and '°' units
        (both outside ASCII, so a regression in utf-8 attribute decoding
        would break at least one of these)."""
        meta = reader.read_hdf_meta(_APS_FIXTURE)
        # Unit 'μm' (U+03BC) round-trips through bytes→utf-8
        _value, units = meta['/measurement/instrument/detection_system/objective/resolution']
        self.assertEqual(units, '\u03bcm')
        # Unit '°' (U+00B0) — separate codepoint range, separate regression surface
        _value, units = meta['/measurement/instrument/detector_motor_stack/setup/roll_cam1']
        self.assertEqual(units, '\u00b0')
        # NaN sensor reading is present and accessible (no decode error)
        value, _units = meta['/measurement/sample/environment/eurotherm1/thermocouple']
        self.assertTrue(np.isnan(float(value)))

    def test_create_standard_meta_dx_matches_golden_values(self):
        std = reader.create_standard_meta(_APS_FIXTURE, file_format='dx')
        self.assertEqual(float(std['energy'][0]), 30.0)
        self.assertEqual(std['energy'][1], 'keV')
        self.assertAlmostEqual(float(std['resolution'][0]), 1.3988939999999994, places=10)
        self.assertEqual(std['resolution'][1], '\u03bcm')
        self.assertEqual(float(std['sample_detector_distance'][0]), 180.0)
        self.assertEqual(std['sample_detector_distance'][1], 'mm')
        self.assertEqual(std['end_time'][0], '2026-11-03T12:29:53-0600')

    def test_fixture_contains_no_known_pii_patterns(self):
        """Guard against anyone re-generating the fixture from a raw file
        and forgetting the sanitization step. Stringifies non-string
        values so numeric PII (badge / proposal / safety IDs) is caught
        even if a future regeneration stores them as ints or floats."""
        meta = reader.read_hdf_meta(_APS_FIXTURE)
        banned = ('Pickering', 'usask', 'Ingrid', 'Saskatchewan',
                  '1008279', '303204', '68737')
        for path, (value, _units) in meta.items():
            # scan string representation of every value, string or numeric
            haystack = value if isinstance(value, str) else str(value)
            for term in banned:
                self.assertNotIn(term, haystack,
                                 "PII %r found in %s: %r" % (term, path, value))


import struct as _struct


class _FakeStream:
    def __init__(self, data):
        self._d = data
    def read(self):
        return self._d


class _FakeOle:
    """Minimal OleFileIO stand-in for testing the OLE helpers and
    _read_ole_metadata without constructing an actual OLE compound
    document (there's no pure-Python OLE writer)."""
    def __init__(self, streams):
        self._s = streams
    def exists(self, k):
        return k in self._s
    def openstream(self, k):
        return _FakeStream(self._s[k])


def _pack_u32(v):
    return _struct.pack("<I", v)


def _pack_f32_array(values):
    return _struct.pack("<{0}f".format(len(values)), *values)


class ole_helpers_test_case(unittest.TestCase):
    """Unit tests for the private OLE helpers used by _read_ole_metadata."""

    # _read_ole_arr

    def test_read_ole_arr_returns_none_for_missing_stream(self):
        self.assertIsNone(
            reader._read_ole_arr(_FakeOle({}), "absent", "<3f"))

    def test_read_ole_arr_decodes_correctly_sized_stream(self):
        # three float32: 1.0, 2.0, 3.0
        data = b"\x00\x00\x80?\x00\x00\x00@\x00\x00@@"
        arr = reader._read_ole_arr(_FakeOle({"foo": data}), "foo", "<3f")
        self.assertEqual(arr.shape, (3,))
        self.assertEqual(arr.dtype, np.dtype("<f4"))
        np.testing.assert_allclose(arr, [1.0, 2.0, 3.0])

    def test_read_ole_arr_truncates_when_stream_is_shorter(self):
        """When the stream holds fewer floats than struct_fmt declares,
        _read_ole_arr logs a warning and returns what's available —
        preserving per-projection correspondence as far as possible
        instead of raising ValueError the way the old np.dtype('<Nf')
        idiom did."""
        # caller asks for 4 floats, stream has 2
        data = b"\x00\x00\x80?\x00\x00\x00@"
        with self.assertLogs(reader.logger, level="WARNING") as captured:
            arr = reader._read_ole_arr(_FakeOle({"foo": data}), "foo", "<4f")
        self.assertEqual(arr.shape, (2,))
        np.testing.assert_allclose(arr, [1.0, 2.0])
        self.assertTrue(
            any("holds 2 float32 values but 4 were expected" in m
                for m in captured.output),
            captured.output,
        )

    def test_read_ole_arr_truncates_when_stream_is_longer(self):
        """A padded stream must not silently misalign per-projection
        metadata. _read_ole_arr truncates to the requested count and
        logs a warning."""
        # caller asks for 2 floats, stream has 3
        data = b"\x00\x00\x80?\x00\x00\x00@\x00\x00@@"
        with self.assertLogs(reader.logger, level="WARNING") as captured:
            arr = reader._read_ole_arr(_FakeOle({"foo": data}), "foo", "<2f")
        self.assertEqual(arr.shape, (2,))
        np.testing.assert_allclose(arr, [1.0, 2.0])
        self.assertTrue(
            any("holds 3 float32 values but 2 were expected" in m
                for m in captured.output),
            captured.output,
        )

    # _decode_ole_string

    def test_decode_ole_string_returns_none_for_none(self):
        self.assertIsNone(reader._decode_ole_string(None))

    def test_decode_ole_string_returns_none_for_all_null_slot(self):
        self.assertIsNone(reader._decode_ole_string(b"\x00" * 50))

    def test_decode_ole_string_strips_trailing_nulls(self):
        self.assertEqual(
            reader._decode_ole_string(b"Zeiss\x00\x00\x00\x00\x00"),
            "Zeiss")

    def test_decode_ole_string_passes_through_str(self):
        self.assertEqual(reader._decode_ole_string("already-str"), "already-str")


class read_ole_metadata_null_paths_test_case(unittest.TestCase):
    """_read_ole_metadata should degrade gracefully when expected
    streams are missing — in particular, missing ImageInfo/Angles
    used to trip a crash on the degrees-to-radians conversion."""

    def test_missing_angles_yields_none_thetas_not_a_crash(self):
        """Regression for the None * np.pi/180 TypeError."""
        streams = {
            "ImageInfo/NoOfImages": _pack_u32(3),
            "ImageInfo/ImageWidth": _pack_u32(100),
            "ImageInfo/ImageHeight": _pack_u32(100),
            "ImageInfo/DataType": _pack_u32(5),
            # positions present; ImageInfo/Angles deliberately absent
            "ImageInfo/XPosition": _pack_f32_array([1.0, 2.0, 3.0]),
            "ImageInfo/YPosition": _pack_f32_array([4.0, 5.0, 6.0]),
            "ImageInfo/ZPosition": _pack_f32_array([7.0, 8.0, 9.0]),
        }
        md = reader._read_ole_metadata(_FakeOle(streams))
        self.assertIsNone(md["thetas"])
        self.assertEqual(md["x_positions"], [1.0, 2.0, 3.0])

    def test_missing_facility_yields_none_not_bytes_blob(self):
        """facility used to come back as b'\\x00\\x00...' because the
        null-strip only ran for reference_filename. Now both go through
        _decode_ole_string."""
        streams = {
            "ImageInfo/NoOfImages": _pack_u32(1),
            "ImageInfo/Angles": _pack_f32_array([0.0]),
            # SampleInfo/Facility absent
        }
        md = reader._read_ole_metadata(_FakeOle(streams))
        self.assertIsNone(md["facility"])

    def test_populated_facility_decodes_to_str(self):
        """When SampleInfo/Facility is populated it comes back as a
        proper Python str, not raw bytes with null padding."""
        # 50-byte slot: "APS" then nulls
        streams = {
            "ImageInfo/NoOfImages": _pack_u32(1),
            "ImageInfo/Angles": _pack_f32_array([0.0]),
            "SampleInfo/Facility": b"APS" + b"\x00" * 47,
        }
        md = reader._read_ole_metadata(_FakeOle(streams))
        self.assertEqual(md["facility"], "APS")

    def test_reference_filename_still_decodes_populated_slot(self):
        """Regression: the dict-only-overwrite path for reference_filename
        used to be a second OLE read; now it's a single decode via
        _decode_ole_string."""
        streams = {
            "ImageInfo/NoOfImages": _pack_u32(1),
            "ImageInfo/Angles": _pack_f32_array([0.0]),
            "ImageInfo/referencefile": b"D:\\flat.xrm" + b"\x00" * 249,
        }
        md = reader._read_ole_metadata(_FakeOle(streams))
        self.assertEqual(md["reference_filename"], "D:\\flat.xrm")


class read_xrm_meta_test_case(unittest.TestCase):
    """read_xrm_meta is the path-based public wrapper that mirrors
    read_hdf_meta for Zeiss/Xradia files."""

    XRM_FIXTURE = os.path.join(TEST_DIR, "test_data/test_chip00.xrm")
    TXRM_FIXTURE = os.path.join(TEST_DIR, "test_data/txrm_test_chip_tomo.txrm")

    def test_read_xrm_meta_returns_dict_with_expected_shape(self):
        md = reader.read_xrm_meta(self.XRM_FIXTURE)
        self.assertIsInstance(md, dict)
        for key in ("image_width", "image_height", "number_of_images",
                    "pixel_size", "thetas", "x_positions", "y_positions",
                    "z_positions", "facility", "reference_filename",
                    "reference"):
            self.assertIn(key, md)

    def test_read_xrm_meta_single_image_metadata_matches_known_values(self):
        md = reader.read_xrm_meta(self.XRM_FIXTURE)
        self.assertEqual(md["image_width"], 512)
        self.assertEqual(md["image_height"], 512)
        self.assertEqual(md["number_of_images"], 1)
        self.assertEqual(len(md["thetas"]), 1)
        self.assertAlmostEqual(md["thetas"][0], np.deg2rad(-0.06), places=5)

    def test_read_xrm_meta_txrm_reports_seven_projections(self):
        md = reader.read_xrm_meta(self.TXRM_FIXTURE)
        self.assertEqual(md["number_of_images"], 7)
        self.assertEqual(len(md["thetas"]), 7)
        self.assertEqual(len(md["x_positions"]), 7)

    def test_read_xrm_meta_accepts_pathlike(self):
        import pathlib
        md = reader.read_xrm_meta(pathlib.Path(self.XRM_FIXTURE))
        self.assertEqual(md["image_width"], 512)

    def test_read_xrm_meta_raises_on_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            reader.read_xrm_meta("/nonexistent/path/to/some.xrm")

    def test_read_xrm_meta_closes_the_ole_file(self):
        """Regression: the wrapper must call OleFileIO.close() in a
        try/finally. Enforced deterministically by wrapping close()
        and counting invocations, so a future refactor that drops the
        try/finally is caught in CI (not merely hoped against)."""
        import unittest.mock as mock
        real_ole_cls = reader.olefile.OleFileIO
        close_calls = [0]

        def _wrapped(*args, **kwargs):
            inst = real_ole_cls(*args, **kwargs)
            real_close = inst.close
            def _counted_close(*a, **kw):
                close_calls[0] += 1
                return real_close(*a, **kw)
            inst.close = _counted_close
            return inst

        with mock.patch.object(reader.olefile, "OleFileIO", _wrapped):
            md = reader.read_xrm_meta(self.XRM_FIXTURE)
        self.assertEqual(md["image_width"], 512)
        self.assertEqual(close_calls[0], 1,
                         "read_xrm_meta must close the OleFileIO handle exactly once")
