#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import bing_key
import re


class BingResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._point = json_content.get('point', {})
        self._address = json_content.get('address', {})

        # proceed with super.__init__
        super(BingResult, self).__init__(json_content)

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
    def state(self):
        pass

    @property
    def country(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def accuracy(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def bbox(self):
        pass


class BingQuery(MultipleResultsQuery):
    """
    Bing Maps REST Services
    =======================
    The Bingâ„¢ Maps REST Services Application Programming Interface (API)
    provides a Representational State Transfer (REST) interface to
    perform tasks such as creating a static map with pushpins, geocoding
    an address, retrieving imagery metadata, or creating a route.

    API Reference
    -------------
    http://msdn.microsoft.com/en-us/library/ff701714.aspx

    Get Bing key
    ------------
    https://www.bingmapsportal.com/
    """
    provider = 'bing'
    method = 'geocode'

    _URL = 'http://dev.virtualearth.net/REST/v1/Locations'
    _RESULT_CLASS = BingResult
    _KEY = bing_key

    def _build_headers(self, provider_key, **kwargs):
        pass

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        # extract the array of JSON objects
        pass


class BingQueryDetail(MultipleResultsQuery):
    provider = 'bing'
    method = 'details'

    _URL = 'http://dev.virtualearth.net/REST/v1/Locations'
    _RESULT_CLASS = BingResult
    _KEY = bing_key

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        # extract the array of JSON objects
        pass


if __name__ == '__main__':
    g = BingQuery('453 Booth Street, Ottawa Ontario')
    g.debug()
