#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import
from geocoder.base import OneResult, MultipleResultsQuery

import logging
import io
import csv
import sys
import requests


PY2 = sys.version_info < (3, 0)
csv_io = io.BytesIO if PY2 else io.StringIO
csv_encode = (lambda input: input) if PY2 else (lambda input: input.encode('utf-8'))
csv_decode = (lambda input: input) if PY2 else (lambda input: input.decode('utf-8'))

LOGGER = logging.getLogger(__name__)


class USCensusBatchResult(OneResult):

    def __init__(self, content):
        self._content = content

        if self._content:
            self._coordinates = tuple(float(pos) for pos in content[1].split(','))

        # proceed with super.__init__
        super(USCensusBatchResult, self).__init__(content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def address(self):
        pass


class USCensusBatch(MultipleResultsQuery):
    """
    US Census Geocoder REST Services
    =======================
    The Census Geocoder is an address look-up tool that converts your address to an approximate coordinate (latitude/longitude) and returns information about the address range that includes the address and the census geography the address is within. The geocoder is available as a web interface and as an API (Representational State Transfer - REST - web-based service).

    API Reference
    -------------
    https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html

    """
    provider = 'uscensus'
    method = 'geocode'

    _URL = 'https://geocoding.geo.census.gov/geocoder/locations/addressbatch'
    _RESULT_CLASS = USCensusBatchResult
    _KEY_MANDATORY = False

    def generate_batch(self, locations):
        pass

    def _build_params(self, locations, provider_key, **kwargs):
        pass

    def _connect(self):
        pass

    def _adapt_results(self, response):
        pass

    def _parse_results(self, response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = USCensusBatch(['4650 Silver Hill Road, Suitland, MD 20746', '42 Chapel Street, New Haven'], benchmark=9)
    g.debug()
