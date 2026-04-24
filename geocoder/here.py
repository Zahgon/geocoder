#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import here_app_id, here_app_code

from geocoder.location import BBox


class HereResult(OneResult):

    def __init__(self, json_content):
        self._display_position = json_content.get('DisplayPosition', {})
        self._address = json_content.get('Address', {})
        self._mapview = json_content.get('MapView', {})

        for item in json_content['Address']['AdditionalData']:
            json_content[item['key']] = item['value']

        super(HereResult, self).__init__(json_content)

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
    def housenumber(self):
        pass

    @property
    def street(self):
        pass

    @property
    def neighborhood(self):
        pass

    @property
    def district(self):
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

    @property
    def quality(self):
        pass

    @property
    def accuracy(self):
        pass

    @property
    def bbox(self):
        pass


class HereQuery(MultipleResultsQuery):
    """
    HERE Geocoding REST API
    =======================
    Send a request to the geocode endpoint to find an address
    using a combination of country, state, county, city,
    postal code, district, street and house number.

    API Reference
    -------------
    https://developer.here.com/rest-apis/documentation/geocoder
    """
    provider = 'here'
    method = 'geocode'
    qualified_address = ['city', 'district', 'postal', 'state', 'country']

    _URL = 'http://geocoder.cit.api.here.com/6.2/geocode.json'
    _RESULT_CLASS = HereResult

    @classmethod
    def _get_api_key(cls, key=None):
        # API key is split between app_id and app_code -> managed in _build_params
        pass

    def _build_params(self, location, provider_key, **kwargs):
        # HERE Credentials
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        # Build intial Tree with results
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = HereQuery("New York City")
    g.debug()
