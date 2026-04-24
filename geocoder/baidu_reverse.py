#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.location import Location
from geocoder.base import OneResult
from geocoder.baidu import BaiduQuery


class BaiduReverseResult(OneResult):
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
    def housenumber(self):
        pass


class BaiduReverse(BaiduQuery):
    """
    Baidu Geocoding API
    ===================
    Baidu Maps Geocoding API is a free open the API, the default quota
    one million times / day.

    Params
    ------
    :param location: Your search location you want geocoded.
    :param key: Baidu API key.
    :param referer: Baidu API referer website.

    References
    ----------
    API Documentation: http://developer.baidu.com/map
    Get Baidu Key: http://lbsyun.baidu.com/apiconsole/key
    """
    provider = 'baidu'
    method = 'reverse'

    _URL = 'http://api.map.baidu.com/geocoder/v2/'
    _RESULT_CLASS = BaiduReverseResult

    def _build_params(self, location, provider_key, **kwargs):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = BaiduReverse("39.983424,116.32298", key='')
    g.debug()
