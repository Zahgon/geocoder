#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery
from geocoder.keys import tamu_key


class TamuResult(OneResult):

    def __init__(self, json_content):
        self.output_geocode = json_content.get('OutputGeocode', {})
        self.parsed_address = json_content.get('ParsedAddress', {})
        self.reference_feature = json_content.get('ReferenceFeature', {})
        self.census_value = json_content.get('CensusValues', [{}])[0].get('CensusValue1', {})
        super(TamuResult, self).__init__(json_content)

    @property
    def lat(self):
        pass

    @property
    def lng(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def accuracy(self):
        pass

    @property
    def confidence(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def street(self):
        pass

    @property
    def address(self):
        pass

    @property
    def city(self):
        pass

    @property
    def state(self):
        pass

    @property
    def postal(self):
        pass

    @property
    def census_tract(self):
        pass

    @property
    def census_block(self):
        pass

    @property
    def census_msa_fips(self):
        pass

    @property
    def census_mcd_fips(self):
        pass

    @property
    def census_metdiv_fips(self):
        pass

    @property
    def census_place_fips(self):
        pass

    @property
    def census_cbsa_fips(self):
        pass

    @property
    def census_state_fips(self):
        pass

    @property
    def census_county_fips(self):
        pass

    @property
    def census_year(self):
        pass


class TamuQuery(MultipleResultsQuery):
    """
    TAMU Geocoding Services
    =======================

    Params
    ------
    :param location: The street address of the location you want geocoded.
    :param city: The city of the location to geocode.
    :param state: The state of the location to geocode.
    :param zipcode: The zipcode of the location to geocode.
    :param key: The API key (use API key "demo" for testing).

    API Reference
    -------------
    https://geoservices.tamu.edu/Services/Geocode/WebService
    """
    provider = 'tamu'
    method = 'geocode'
    CENSUSYEARS = ['1990', '2000', '2010']

    _URL = 'https://geoservices.tamu.edu/Services/Geocode/WebService' \
           '/GeocoderWebServiceHttpNonParsed_V04_01.aspx'
    _RESULT_CLASS = TamuResult
    _KEY = tamu_key

    def _build_params(self, location, provider_key, **kwargs):
        # city, state, zip
        pass

    def _catch_errors(self, json_response):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = TamuQuery(
        '595 Market Street',
        city='San Francisco',
        state='CA',
        zipcode='94105')

    g.debug()
