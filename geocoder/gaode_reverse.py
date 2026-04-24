#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.location import Location
from geocoder.base import OneResult
from geocoder.gaode import GaodeQuery


class GaodeReverseResult(OneResult):

    @property
    def ok(self):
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
    def township(self):
        pass

    @property
    def towncode(self):
        pass

    @property
    def housenumber(self):
        pass


class GaodeReverse(GaodeQuery):
    """
    Gaode GeoReverse API
    ===================
    Gaode Maps GeoReverse API is a free open the API, the default quota
    2000 times / day.

    Params
    ------
    :param location: Your search location you want geocoded.
    :param key: Gaode API key.
    :param referer: Gaode API referer website.

    References
    ----------
    API Documentation: http://lbs.amap.com/api/webservice/guide/api/georegeo
    Get Gaode AMap Key: http://lbs.amap.com/dev/
    """
    provider = 'gaode'
    method = 'reverse'

    _URL = 'http://restapi.amap.com/v3/geocode/regeo'
    _RESULT_CLASS = GaodeReverseResult

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = GaodeReverse("39.971577, 116.506142")
    g.debug()
