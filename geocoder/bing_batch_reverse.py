#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import, print_function
from geocoder.bing_batch import BingBatch, BingBatchResult

import io
import csv
import sys

PY2 = sys.version_info < (3, 0)
csv_io = io.BytesIO if PY2 else io.StringIO
csv_encode = (lambda input: input) if PY2 else (lambda input: input.encode('utf-8'))
csv_decode = (lambda input: input) if PY2 else (lambda input: input.decode('utf-8'))


class BingBatchReverseResult(BingBatchResult):

    @property
    def address(self):
        pass

    @property
    def city(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def state(self):
        pass

    @property
    def country(self):
        pass

    @property
    def ok(self):
        pass

    def debug(self, verbose=True):
        with csv_io() as output:
            print('\n', file=output)
            print('Bing Batch result\n', file=output)
            print('-----------\n', file=output)
            print(self._content, file=output)

            if verbose:
                print(output.getvalue())

            return [None, None]


class BingBatchReverse(BingBatch):

    method = 'batch_reverse'
    _RESULT_CLASS = BingBatchReverseResult

    def generate_batch(self, locations):
        pass

    def _adapt_results(self, response):
        # print(type(response))
        pass


if __name__ == '__main__':
    g = BingBatchReverse([(40.7943, -73.970859), (48.845580, 2.321807)], key=None)
    g.debug()
