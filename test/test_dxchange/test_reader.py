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
