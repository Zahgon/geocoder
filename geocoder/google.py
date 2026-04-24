#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import
import six
from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import google_key, google_client, google_client_secret
from collections import OrderedDict
import ratelim


class GoogleResult(OneResult):

    def __init__(self, json_content):
        # flatten geometry
        geometry = json_content.get('geometry', {})
        self._location = geometry.get('location', {})
        self._location_type = geometry.get('location_type', {})
        self._viewport = geometry.get('viewport', {})

        # Parse address components with short & long names
        for item in json_content['address_components']:
            for category in item['types']:
                json_content.setdefault(category, {})
                json_content[category]['long_name'] = item['long_name']
                json_content[category]['short_name'] = item['short_name']

        # proceed with super.__init__
        super(GoogleResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def place(self):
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

    @property
    def address(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def subpremise(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def street(self):
        pass

    @property
    def street_long(self):
        pass

    @property
    def road_long(self):
        pass

    @property
    def neighborhood(self):
        pass

    @property
    def sublocality(self):
        pass

    @property
    def city(self):
        pass

    @property
    def city_long(self):
        pass

    @property
    def postal_town(self):
        pass

    @property
    def postal_town_long(self):
        pass

    @property
    def county(self):
        pass

    @property
    def state(self):
        pass

    @property
    def state_long(self):
        pass

    @property
    def province_long(self):
        pass

    @property
    def country(self):
        pass

    @property
    def country_long(self):
        pass


class GoogleQuery(MultipleResultsQuery):
    """
    Google Geocoding API
    ====================
    Geocoding is the process of converting addresses into geographic
    coordinates (like latitude 37.423021 and longitude -122.083739),
    which you can use to place markers or position the map.
    API Reference
    -------------
    https://developers.google.com/maps/documentation/geocoding

    For ambiguous queries or 'nearby' type queries, use the Places Text Search instead.
    https://developers.google.com/maps/documentation/geocoding/best-practices#automated-system

    Parameters
    ----------
    :param location: Your search location you want geocoded.
    :param components: Component Filtering
    :param method: (default=geocode) Use the following:
        > geocode
        > places
        > reverse
        > timezone
        > elevation
    :param key: Your Google developers free key.
    :param language: 2-letter code of preferred language of returned address elements.
    :param client: Google for Work client ID. Use with client_secret. Cannot use with key parameter
    :param client_secret: Google for Work client secret. Use with client.
    """
    provider = 'google'
    method = 'geocode'

    _URL = 'https://maps.googleapis.com/maps/api/geocode/json'
    _RESULT_CLASS = GoogleResult
    _KEY = google_key
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _location_init(self, location, **kwargs):
        pass

    def _encode_params(self, params):
        # turn non-empty params into sorted list in order to maintain signature validity.
        # Requests will honor the order.
        pass

    def _sign_url(self, base_url=None, params=None, client_secret=None):
        """ Sign a request URL with a Crypto Key.
        Usage:
        from urlsigner import sign_url
        signed_url = sign_url(base_url=my_url,
                              params=url_params,
                              client_secret=CLIENT_SECRET)
        Args:
        base_url - The trunk of the URL to sign. E.g. https://maps.googleapis.com/maps/api/geocode/json
        params - List of tuples of URL parameters INCLUDING YOUR CLIENT ID ('client','gme-...')
        client_secret - Your Crypto Key from Google for Work
        Returns:
        The signature as a dictionary #signed request URL
        """
        pass

    def rate_limited_get(self, *args, **kwargs):
        pass

    @ratelim.greedy(2500, 60 * 60 * 24)
    @ratelim.greedy(10, 1)
    def rate_limited_get_for_dev(self, *args, **kwargs):
        pass

    @ratelim.greedy(100000, 60 * 60 * 24)  # Google for Work daily limit
    @ratelim.greedy(50, 1)  # Google for Work limit per second
    def rate_limited_get_for_work(self, *args, **kwargs):
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    g = GoogleQuery('11 Wall Street, New York')
    g.debug()
