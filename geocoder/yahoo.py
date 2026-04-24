#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class YahooResult(OneResult):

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
    def street(self):
        pass

    @property
    def neighborhood(self):
        pass

    @property
    def city(self):
        pass

    @property
    def county(self):
        pass

    @property
    def state(self):
        pass

    @property
    def country(self):
        pass

    @property
    def hash(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def postal(self):
        pass


class YahooQuery(MultipleResultsQuery):
    """
    Yahoo BOSS Geo Services
    =======================
    Yahoo PlaceFinder is a geocoding Web service that helps developers make
    their applications location-aware by converting street addresses or
    place names into geographic coordinates (and vice versa).

    API Reference
    -------------
    https://developer.yahoo.com/boss/geo/
    """
    provider = 'yahoo'
    method = 'geocode'

    _URL = 'https://sgws2.maps.yahoo.com/FindLocation'
    _RESULT_CLASS = YahooResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = YahooQuery('1552 Payette dr., Ottawa, ON')
    g.debug()
