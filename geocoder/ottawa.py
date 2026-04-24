#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging
import re

from geocoder.base import OneResult, MultipleResultsQuery


class OttawaResult(OneResult):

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
    def city(self):
        pass

    @property
    def state(self):
        pass

    @property
    def country(self):
        pass

    @property
    def address(self):
        pass

    @property
    def accuracy(self):
        pass


class OttawaQuery(MultipleResultsQuery):
    """
    Ottawa ArcGIS REST Services
    ===========================
    Geocoding is the process of assigning a location, usually in the form of
    coordinate values (points), to an address by comparing the descriptive
    location elements in the address to those present in the reference
    material. Addresses come in many forms, ranging from the common address
    format of a house number followed by the street name and succeeding
    information to other location descriptions such as postal zone or census
    tract. An address includes any type of information that distinguishes
    a place.

    API Reference
    -------------
    http://maps.ottawa.ca/ArcGIS/rest/services/compositeLocator/GeocodeServer/findAddressCandidates
    """
    provider = 'ottawa'
    method = 'geocode'

    _URL = 'http://maps.ottawa.ca/ArcGIS/rest/services/compositeLocator/GeocodeServer/findAddressCandidates'
    _RESULT_CLASS = OttawaResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = OttawaQuery('1552 Payette dr.')
    g.debug()
