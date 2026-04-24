#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.base import OneResult
from geocoder.arcgis import ArcgisQuery
from geocoder.location import Location


class ArcgisReverseResult(OneResult):

    @property
    def ok(self):
        pass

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
    def city(self):
        pass

    @property
    def neighborhood(self):
        pass

    @property
    def region(self):
        pass

    @property
    def country(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def state(self):
        pass


class ArcgisReverse(ArcgisQuery):
    """
    ArcGIS REST API
    =======================
    The World Geocoding Service finds addresses and places in all supported countries
    from a single endpoint. The service can find point locations of addresses,
    business names, and so on.  The output points can be visualized on a map,
    inserted as stops for a route, or loaded as input for a spatial analysis.
    an address, retrieving imagery metadata, or creating a route.

    API Reference
    -------------
    https://developers.arcgis.com/rest/geocode/api-reference/geocoding-reverse-geocode.htm
    """
    provider = 'arcgis'
    method = 'reverse'

    _URL = 'https://geocode.arcgis.com/arcgis/rest/services/World/GeocodeServer/reverseGeocode'
    _RESULT_CLASS = ArcgisReverseResult

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

    def _catch_errors(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = ArcgisReverse("45.404702, -75.704150")
    g.debug()
