#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import, print_function
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import bing_key

import time
import io
import requests
import logging
import sys

PY2 = sys.version_info < (3, 0)
csv_io = io.BytesIO if PY2 else io.StringIO

LOGGER = logging.getLogger(__name__)


class BingBatchResult(OneResult):

    def __init__(self, content):
        self._content = content

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    def debug(self, verbose=True):
        with csv_io() as output:
            print('\n', file=output)
            print('{} result\n'.format(self.__class__.__name__), file=output)
            print('-----------\n', file=output)
            print(self._content, file=output)

            if verbose:
                print(output.getvalue())

            return [None, None]


class BingBatch(MultipleResultsQuery):
    """
    Bing Maps REST Services
    =======================
    The Bingâ„¢ Maps REST Services Application Programming Interface (API)
    provides a Representational State Transfer (REST) interface to
    perform tasks such as creating a static map with pushpins, geocoding
    an address, retrieving imagery metadata, or creating a route.

    API Reference
    -------------
    http://msdn.microsoft.com/en-us/library/ff701714.aspx

    Dataflow Reference
    ------------------
    https://msdn.microsoft.com/en-us/library/ff701733.aspx

    """
    provider = 'bing'

    _URL = u'http://spatial.virtualearth.net/REST/v1/Dataflows/Geocode'
    _BATCH_TIMEOUT = 60
    _BATCH_WAIT = 5

    _RESULT_CLASS = BingBatchResult
    _KEY = bing_key

    def extract_resource_id(self, response):
        pass

    def is_job_done(self, job_id):
        pass

    def get_job_result(self, job_id):
        pass

    def _build_params(self, locations, provider_key, **kwargs):
        pass

    def _build_headers(self, provider_key, **kwargs):
        pass

    def _connect(self):
        pass

    def _parse_results(self, response):
        pass
