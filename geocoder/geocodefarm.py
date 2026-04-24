#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import geocodefarm_key


class GeocodeFarmResult(OneResult):

    def __init__(self, json_content):
        # create safe shortcuts
        self._coordinates = json_content.get('COORDINATES', {})
        self._boundaries = json_content.get('BOUNDARIES', {})
        self._address = json_content.get('ADDRESS', {})
        self._location_details = json_content.get('LOCATION_DETAILS', {})

        # proceed with super.__init__
        super(GeocodeFarmResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def accuracy(self):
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

    @property
    def postal(self):
        pass

    @property
    def elevation(self):
        return self._location_details.get('elevation')

    @property
    def timezone_long(self):
        pass

    @property
    def timezone_short(self):
        pass


class GeocodeFarmQuery(MultipleResultsQuery):
    """
    Geocode.Farm
    ============
    Geocode.Farm is one of the few providers that provide this highly
    specialized service for free. We also have affordable paid plans, of
    course, but our free services are of the same quality and provide the same
    results. The major difference between our affordable paid plans and our
    free API service is the limitations. On one of our affordable paid plans
    your limit is set based on the plan you signed up for, starting at 25,000
    query requests per day (API calls). On our free API offering, you are
    limited to 250 query requests per day (API calls).

    Params
    ------
    :param location: The string to search for. Usually a street address.
    :param key: (optional) API Key. Only Required for Paid Users.
    :param lang: (optional) 2 digit lanuage code to return results in. Currently only "en"(English) or "de"(German) supported.
    :param country: (optional) The country to return results in. Used for biasing purposes and may not fully filter results to this specific country.

    API Reference
    -------------
    https://geocode.farm/geocoding/free-api-documentation/
    """
    provider = 'geocodefarm'
    method = 'geocode'

    _URL = 'https://www.geocode.farm/v3/json/forward/'
    _RESULT_CLASS = GeocodeFarmResult
    _KEY = geocodefarm_key
    _KEY_MANDATORY = False

    def __init__(self, location, **kwargs):
        super(GeocodeFarmQuery, self).__init__(location, **kwargs)

        self.api_status = {}
        self.api_account = {}

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass

    def _parse_results(self, json_response):
        pass

    @property
    def access(self):
        pass

    @property
    def address_provided(self):
        pass

    @property
    def ip_address(self):
        pass

    @property
    def distribution_license(self):
        pass

    @property
    def usage_limit(self):
        pass

    @property
    def used_today(self):
        pass

    @property
    def used_total(self):
        pass

    @property
    def first_used(self):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = GeocodeFarmQuery("New York City")
    g.debug()
