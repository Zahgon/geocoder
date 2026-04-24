#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.location import BBox
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import tomtom_key


class TomtomResult(OneResult):

    def __init__(self, json_content):
        self._address = json_content['address']
        super(TomtomResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def geohash(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def bbox(self):
        pass

    @property
    def address(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def street(self):
        pass

    @property
    def road(self):
        pass

    @property
    def city(self):
        pass

    @property
    def state(self):
        pass

    @property
    def country(self):
        pass

    @property
    def postal(self):
        pass


class TomtomQuery(MultipleResultsQuery):
    """
    Geocoding API
    =============
    The Geocoding API gives developers access to TomTomâ€™s first class geocoding service.
    Developers may call this service through either a single or batch geocoding request.
    This service supports global coverage, with house number level matching in over 50 countries,
    and address point matching where available.

    API Reference
    -------------
    https://developer.tomtom.com/tomtom-maps-apis-developers
    """
    provider = 'tomtom'
    method = 'geocode'

    _URL = 'https://api.tomtom.com/search/2/geocode/{0}.json'
    _RESULT_CLASS = TomtomResult
    _KEY = tomtom_key

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _before_initialize(self, location, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

    def _catch_errors(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = TomtomQuery('1552 Payette dr., Ottawa')
    g.debug()
