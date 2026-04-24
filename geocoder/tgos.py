#!/usr/bin/python
# coding: utf8

import re
import requests
import logging

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import tgos_key


class TgosResult(OneResult):

    def __init__(self, json_content, language):
        super(TgosResult, self).__init__(json_content)
        self.language = language

    @property
    def quality(self):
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
    def housenumber(self):
        pass

    @property
    def street(self):
        pass

    @property
    def state(self):
        pass

    @property
    def city(self):
        pass

    @property
    def country(self):
        pass

    # TGOS specific attributes
    # ========================
    @property
    def alley(self):
        pass

    @property
    def lane(self):
        pass

    @property
    def neighborhood(self):
        pass

    @property
    def number(self):
        pass

    @property
    def road(self):
        pass

    @property
    def section(self):
        pass

    @property
    def sub_alley(self):
        pass

    @property
    def tong(self):
        pass

    @property
    def village(self):
        pass

    @property
    def county(self):
        pass

    @property
    def name(self):
        pass

    @property
    def town(self):
        pass

    @property
    def type(self):
        pass


class TgosQuery(MultipleResultsQuery):
    '''
    TGOS Geocoding Service

    TGOS Map is official map service of Taiwan.

    API Reference
    -------------
    http://api.tgos.nat.gov.tw/TGOS_MAP_API/Web/Default.aspx
    '''
    provider = 'tgos'
    method = 'geocode'

    _URL = 'http://gis.tgos.nat.gov.tw/TGLocator/TGLocator.ashx'
    _RESULT_CLASS = TgosResult
    _KEY = tgos_key

    @classmethod
    def _get_api_key(cls, key=None):
        # Retrieves API Key from method argument first, then from Environment variables
        pass

    @classmethod
    def _get_tgos_key(cls):
        pass

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _before_initialize(self, location, **kwargs):
        # Custom language output
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass

    def _parse_results(self, json_response):
        # overriding method to pass language to every result
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = TgosQuery('å�°åŒ—å¸‚å…§æ¹–å�€å…§æ¹–è·¯ä¸€æ®µ735è™Ÿ', language='en')
    g.debug()
