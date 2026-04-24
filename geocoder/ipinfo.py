#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.location import Location


class IpinfoResult(OneResult):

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
    def country(self):
        pass

    @property
    def hostname(self):
        pass

    @property
    def ip(self):
        return self.raw.get('ip')

    @property
    def org(self):
        pass


class IpinfoQuery(MultipleResultsQuery):
    """
    API Reference
    -------------
    https://ipinfo.io
    """
    provider = 'ipinfo'
    method = 'geocode'

    _URL = 'http://ipinfo.io/json'
    _RESULT_CLASS = IpinfoResult
    _KEY_MANDATORY = False

    def _before_initialize(self, location, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = IpinfoQuery('8.8.8.8')
    g.debug()
