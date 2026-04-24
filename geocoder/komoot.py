#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.location import BBox
from geocoder.base import OneResult, MultipleResultsQuery


class KomootResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._geometry = json_content.get('geometry', {})
        self._properties = json_content.get('properties', {})

        # proceed with super.__init__
        super(KomootResult, self).__init__(json_content)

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
        # Ontario, Canada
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

    @property
    def osm_id(self):
        pass

    @property
    def osm_value(self):
        pass

    @property
    def osm_key(self):
        pass

    @property
    def osm_type(self):
        pass


class KomootQuery(MultipleResultsQuery):
    """
    Komoot REST API
    =======================

    API Reference
    -------------
    http://photon.komoot.de
    """
    provider = 'komoot'
    method = 'geocode'

    _URL = 'http://photon.komoot.de/api'
    _RESULT_CLASS = KomootResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = KomootQuery('Ottawa Ontario', maxRows=3)
    g.debug()
