#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging
import requests
import ratelim

from geocoder.base import OneResult, MultipleResultsQuery


class FreeGeoIPResult(OneResult):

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
    def postal(self):
        pass

    @property
    def city(self):
        pass

    @property
    def state(self):
        pass

    @property
    def region_code(self):
        pass

    @property
    def country(self):
        pass

    @property
    def country_code3(self):
        pass

    @property
    def continent(self):
        pass

    @property
    def timezone(self):
        return self.raw.get('timezone')

    @property
    def area_code(self):
        pass

    @property
    def dma_code(self):
        pass

    @property
    def offset(self):
        pass

    @property
    def organization(self):
        pass

    @property
    def ip(self):
        return self.raw.get('ip')

    @property
    def time_zone(self):
        pass


class FreeGeoIPQuery(MultipleResultsQuery):
    """
    FreeGeoIP.net
    =============
    freegeoip.net provides a public HTTP API for software developers to
    search the geolocation of IP addresses. It uses a database of IP addresses
    that are associated to cities along with other relevant information like
    time zone, latitude and longitude.

    You're allowed up to 10,000 queries per hour by default. Once this
    limit is reached, all of your requests will result in HTTP 403,
    forbidden, until your quota is cleared.

    API Reference
    -------------
    http://freegeoip.net/
    """
    provider = 'freegeoip'
    method = 'geocode'

    _URL = 'https://freegeoip.net/json/'
    _RESULT_CLASS = FreeGeoIPResult
    _KEY_MANDATORY = False

    def _before_initialize(self, location, **kwargs):
        pass

    @staticmethod
    @ratelim.greedy(10000, 60 * 60)
    def rate_limited_get(*args, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = FreeGeoIPQuery('99.240.181.199')
    g.debug()
