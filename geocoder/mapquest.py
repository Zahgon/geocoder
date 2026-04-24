#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import mapquest_key

from geocoder.location import BBox


class MapquestResult(OneResult):

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def street(self):
        pass

    @property
    def address(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def neighborhood(self):
        pass

    @property
    def city(self):
        pass

    @property
    def county(self):
        pass

    @property
    def state(self):
        pass

    @property
    def country(self):
        pass


class MapquestQuery(MultipleResultsQuery):
    """
    MapQuest
    ========
    The geocoding service enables you to take an address and get the
    associated latitude and longitude. You can also use any latitude
    and longitude pair and get the associated address. Three types of
    geocoding are offered: address, reverse, and batch.

    API Reference
    -------------
    http://www.mapquestapi.com/geocoding/
    """
    provider = 'mapquest'
    method = 'geocode'

    _URL = 'http://www.mapquestapi.com/geocoding/v1/address'
    _RESULT_CLASS = MapquestResult
    _KEY = mapquest_key

    def _build_headers(self, provider_key, **kwargs):
        pass

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    g = MapquestQuery('Ottawa', maxRows=3)
    g.debug()
