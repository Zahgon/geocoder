#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import gaode_key


class GaodeResult(OneResult):

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def address(self):
        pass

    @property
    def country(self):
        pass

    @property
    def province(self):
        pass

    @property
    def state(self):
        pass

    @property
    def city(self):
        pass

    @property
    def district(self):
        pass

    @property
    def street(self):
        pass

    @property
    def adcode(self):
        pass

    @property
    def housenumber(self):
        pass


class GaodeQuery(MultipleResultsQuery):
    """
    Gaode AMap Geocoding API
    ===================
    Gaode Maps Geocoding API is a free open the API, the default quota
    2000 times / day.

    Params
    ------
    :param location: Your search location you want geocoded.
    :param key: Gaode API key.

    References
    ----------
    API Documentation: http://lbs.amap.com/api/webservice/guide/api/georegeo
    Get AMap Key: http://lbs.amap.com/dev/
    """
    provider = 'gaode'
    method = 'geocode'

    _URL = 'http://restapi.amap.com/v3/geocode/geo'
    _RESULT_CLASS = GaodeResult
    _KEY = gaode_key

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _build_headers(self, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = GaodeQuery('å°†å�°è·¯')
    g.debug()
