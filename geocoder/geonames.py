#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import json
import logging

from geocoder.base import MultipleResultsQuery, OneResult
from geocoder.keys import geonames_username
from geocoder.location import BBox

LOGGER = logging.getLogger(__name__)


class GeonamesResult(OneResult):

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def geonames_id(self):
        pass

    @property
    def address(self):
        pass

    @property
    def feature_class(self):
        pass

    @property
    def class_description(self):
        pass

    @property
    def code(self):
        pass

    @property
    def description(self):
        pass

    @property
    def state(self):
        pass

    @property
    def state_code(self):
        pass

    @property
    def country(self):
        pass

    @property
    def country_code(self):
        pass

    @property
    def population(self):
        pass


class GeonamesQuery(MultipleResultsQuery):
    """
    GeoNames REST Web Services
    ==========================
    GeoNames is mainly using REST webservices. Find nearby postal codes / reverse geocoding
    This service comes in two flavors.You can either pass the lat/long or a postalcode/placename.

    API Reference
    -------------
    http://www.geonames.org/export/web-services.html
    """
    provider = 'geonames'
    method = 'geocode'

    _URL = 'http://api.geonames.org/searchJSON'
    _RESULT_CLASS = GeonamesResult
    _KEY = geonames_username

    def _build_params(self, location, provider_key, **kwargs):
        """Will be overridden according to the targetted web service"""
        pass

    def _catch_errors(self, json_response):
        """ Changed: removed check on number of elements:
            - totalResultsCount not sytematically returned (e.g in hierarchy)
            - done in base.py
        """
        pass

    def _adapt_results(self, json_response):
        # extract the array of JSON objects
        pass


if __name__ == '__main__':
    g = GeonamesQuery('Ottawa, Ontario', maxRows=1)
    print(json.dumps(g.geojson, indent=4))
    g.debug()
