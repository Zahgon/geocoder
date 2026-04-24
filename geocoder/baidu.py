#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

from collections import OrderedDict
import logging
import re
import six

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import baidu_key, baidu_security_key


class BaiduResult(OneResult):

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
    def confidence(self):
        pass


class BaiduQuery(MultipleResultsQuery):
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
    method = 'geocode'

    _URL = 'http://api.map.baidu.com/geocoder/v2/'
    _RESULT_CLASS = BaiduResult
    _KEY = baidu_key

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _encode_params(self, params):
        # maintain the order of the parameters during signature creation when returning the results
        # signature is added to the end of the parameters
        pass

    def _sign_url(self, base_url, params, security_key):
        """
        Signs a request url with a security key.
        """
        pass

    def _build_headers(self, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

    def _catch_errors(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = BaiduQuery('å°†å�°è·¯', key='')
    g.debug()
