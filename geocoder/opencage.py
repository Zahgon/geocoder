#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.location import BBox
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import opencage_key


class OpenCageResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._geometry = json_content.get('geometry', {})
        self._components = json_content.get('components', {})
        self._annotations = json_content.get('annotations', {})
        self._bounds = json_content.get('bounds', {})

        # proceed with super.__init__
        super(OpenCageResult, self).__init__(json_content)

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
    def house_aliases(self):
        pass

    @property
    def house(self):
        pass

    @property
    def building(self):
        pass

    @property
    def public_building(self):
        pass

    @property
    def street_aliases(self):
        pass

    @property
    def street(self):
        pass

    @property
    def footway(self):
        pass

    @property
    def road(self):
        pass

    @property
    def street_name(self):
        pass

    @property
    def residential(self):
        pass

    @property
    def path(self):
        pass

    @property
    def pedestrian(self):
        pass

    @property
    def neighbourhood_aliases(self):
        pass

    @property
    def neighbourhood(self):
        pass

    @property
    def suburb(self):
        pass

    @property
    def city_district(self):
        pass

    @property
    def city_aliases(self):
        pass

    @property
    def city(self):
        pass

    @property
    def town(self):
        pass

    @property
    def county(self):
        pass

    @property
    def village_aliases(self):
        pass

    @property
    def village(self):
        pass

    @property
    def hamlet(self):
        pass

    @property
    def locality(self):
        pass

    @property
    def state_aliases(self):
        pass

    @property
    def state(self):
        pass

    @property
    def province(self):
        pass

    @property
    def state_code(self):
        pass

    @property
    def state_district(self):
        pass

    @property
    def country(self):
        pass

    @property
    def country_code(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def postcode(self):
        pass

    @property
    def continent(self):
        pass

    @property
    def island(self):
        pass

    @property
    def region(self):
        pass

    @property
    def confidence(self):
        pass

    @property
    def w3w(self):
        return self._annotations.get('what3words', {}).get('words')

    @property
    def mgrs(self):
        pass

    @property
    def geohash(self):
        pass

    @property
    def callingcode(self):
        pass

    @property
    def Maidenhead(self):
        pass

    @property
    def DMS(self):
        pass

    @property
    def Mercator(self):
        pass

    @property
    def bbox(self):
        pass


class OpenCageQuery(MultipleResultsQuery):
    """
    OpenCage Geocoding Services
    ===========================
    OpenCage Geocoder simple, easy, and open geocoding for the entire world
    Our API combines multiple geocoding systems in the background.
    Each is optimized for different parts of the world and types of requests.
    We aggregate the best results from open data sources and algorithms so you don't have to.
    Each is optimized for different parts of the world and types of requests.

    API Reference
    -------------
    https://geocoder.opencagedata.com/api
    """
    provider = 'opencage'
    method = 'geocode'

    _URL = 'http://api.opencagedata.com/geocode/v1/json'
    _RESULT_CLASS = OpenCageResult
    _KEY = opencage_key

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        # special license attribute
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = OpenCageQuery('1552 Payette dr., Ottawa')
    g.debug()
