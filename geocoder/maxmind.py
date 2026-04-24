#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class MaxmindResults(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._location = json_content.get('location', {})
        self._traits = json_content.get('traits', {})

        # proceed with super.__init__
        super(MaxmindResults, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def timezone(self):
        return self._location.get('time_zone')

    @property
    def metro_code(self):
        pass

    @property
    def domain(self):
        pass

    @property
    def isp(self):
        pass

    @property
    def organization(self):
        pass

    @property
    def ip(self):
        return self._traits.get('ip_address')

    @property
    def postal(self):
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
    def country_code(self):
        pass

    @property
    def continent(self):
        pass

    @property
    def continent_code(self):
        pass

    @property
    def address(self):
        pass


class MaxmindQuery(MultipleResultsQuery):
    """
    MaxMind's GeoIP2
    =======================
    MaxMind's GeoIP2 products enable you to identify the location,
    organization, connection speed, and user type of your Internet
    visitors. The GeoIP2 databases are among the most popular and
    accurate IP geolocation databases available.

    API Reference
    -------------
    https://www.maxmind.com/en/geolocation_landing
    """
    provider = 'maxmind'
    method = 'geocode'

    _URL = 'https://www.maxmind.com/geoip/v2.0/city_isp_org/{0}'
    _RESULT_CLASS = MaxmindResults
    _KEY_MANDATORY = False

    def _build_headers(self, provider_key, **kwargs):
        pass

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _before_initialize(self, location, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = MaxmindQuery('8.8.8.8')
    g.debug()
