#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.location import Location
from geocoder.base import OneResult
from geocoder.uscensus import USCensusQuery


class USCensusReverseResult(OneResult):

    @property
    def ok(self):
        pass

    @property
    def state(self):
        pass

    @property
    def statenumber(self):
        pass

    @property
    def county(self):
        pass

    @property
    def countynumber(self):
        pass

    @property
    def tract(self):
        pass

    @property
    def tractnumber(self):
        pass

    @property
    def block(self):
        pass

    @property
    def blocknumber(self):
        pass

    @property
    def geoid(self):
        pass


class USCensusReverse(USCensusQuery):
    """
    US Census Geocoder REST Services
    =======================
    The Census Geocoder is an address look-up tool that converts your address to an approximate coordinate (latitude/longitude) and returns information about the address range that includes the address and the census geography the address is within. The geocoder is available as a web interface and as an API (Representational State Transfer - REST - web-based service).

    API Reference
    -------------
    https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.pdf

    """
    provider = 'uscensus'
    method = 'reverse'

    _URL = 'https://geocoding.geo.census.gov/geocoder/geographies/coordinates'
    _RESULT_CLASS = USCensusReverseResult

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = USCensusReverse([38.846542, -76.92691])
    g.debug()
