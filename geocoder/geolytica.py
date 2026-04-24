#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class GeolyticaResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._standard = json_content.get('standard', {})

        # proceed with super.__init__
        super(GeolyticaResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def street(self):
        pass

    @property
    def city(self):
        pass

    @property
    def state(self):
        pass

    @property
    def address(self):
        pass


class GeolyticaQuery(MultipleResultsQuery):
    """
    Geocoder.ca
    ===========
    A Canadian and US location geocoder.

    API Reference
    -------------
    http://geocoder.ca/?api=1
    """
    provider = 'geolytica'
    method = 'geocode'

    _URL = 'http://geocoder.ca'
    _RESULT_CLASS = GeolyticaResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = GeolyticaQuery('1552 Payette dr., Ottawa')
    g.debug()
