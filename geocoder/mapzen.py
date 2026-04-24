#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.location import BBox
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import mapzen_key


class MapzenResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._geometry = json_content.get('geometry', {})
        self._properties = json_content.get('properties', {})

        # proceed with super.__init__
        super(MapzenResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def bbox(self):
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
    def neighbourhood(self):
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
    def postal(self):
        pass

    @property
    def gid(self):
        pass

    @property
    def id(self):
        pass


class MapzenQuery(MultipleResultsQuery):
    """
    Mapzen REST API
    =======================

    API Reference
    -------------
    https://mapzen.com/documentation/search/search/
    """
    provider = 'mapzen'
    method = 'geocode'

    _URL = 'https://search.mapzen.com/v1/search'
    _RESULT_CLASS = MapzenResult
    _KEY = mapzen_key

    def __init__(self, *args, **kwargs):
        raise DeprecationWarning('MapZen shut down as of January 2018: https://mapzen.com/blog/shutdown')

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = MapzenQuery('201 Spear Street, San Francisco')
    g.debug()
