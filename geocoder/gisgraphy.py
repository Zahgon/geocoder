#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class GisgraphyResult(OneResult):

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
    def country(self):
        pass

    @property
    def state(self):
        pass

    @property
    def city(self):
        pass

    @property
    def street(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def postal(self):
        pass


class GisgraphyQuery(MultipleResultsQuery):
    """
    Gisgraphy REST API
    =======================

    API Reference
    -------------
    http://www.gisgraphy.com/documentation/user-guide.php
    """
    provider = 'gisgraphy'
    method = 'geocode'

    _URL = 'https://services.gisgraphy.com/geocoding/'
    _RESULT_CLASS = GisgraphyResult
    _KEY_MANDATORY = False
    
    def _build_headers(self, provider_key, **kwargs):
        pass

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = GisgraphyQuery('Ottawa Ontario', maxRows=3)
    g.debug()
