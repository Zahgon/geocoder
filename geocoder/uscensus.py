#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import re
import logging

from geocoder.base import OneResult, MultipleResultsQuery


class USCensusResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._coordinates = json_content.get('coordinates', {})
        self._address_components = json_content.get('addressComponents', {})

        # proceed with super.__init__
        super(USCensusResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def address(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def fromhousenumber(self):
        pass

    @property
    def tohousenumber(self):
        pass

    @property
    def streetname(self):
        pass

    @property
    def prequalifier(self):
        pass

    @property
    def predirection(self):
        pass

    @property
    def pretype(self):
        pass

    @property
    def suffixtype(self):
        pass

    @property
    def suffixdirection(self):
        pass

    @property
    def suffixqualifier(self):
        pass

    @property
    def city(self):
        pass

    @property
    def state(self):
        pass

    @property
    def postal(self):
        pass


class USCensusQuery(MultipleResultsQuery):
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

    _URL = 'https://geocoding.geo.census.gov/geocoder/locations/onelineaddress'
    _RESULT_CLASS = USCensusResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = USCensusQuery('4600 Silver Hill Road, Suitland, MD 20746', benchmark=9)
    g.debug()
