#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class OttawaParcelIdResult(OneResult):

    @property
    def ok(self):
        pass

    @property
    def address_id(self):
        pass


class OttawaParcelIdQuery(MultipleResultsQuery):
    # XXX 8 sept 2017: Service still available ? not documented and returning 403

    _URL = 'http://maps.ottawa.ca/arcgis/rest/services/Property_Parcels/MapServer/find'
    _RESULT_CLASS = OttawaParcelIdResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


class OttawaParcelResult(OneResult):

    @property
    def ok(self):
        pass

    @property
    def length(self):
        """Length in Feet (f)"""
        pass

    @property
    def area(self):
        """Square Foot Area (sqft)"""
        pass

    @property
    def frontage(self):
        """Length in Feet (f)"""
        pass

    @property
    def municipality(self):
        pass

    @property
    def housenumber(self):
        pass

    @property
    def suffix(self):
        pass

    @property
    def public_land(self):
        pass

    @property
    def street(self):
        pass

    @property
    def legal_unit(self):
        pass

    @property
    def pin(self):
        pass

    @property
    def geometry(self):
        pass

    @property
    def postal(self):
        pass

    def _clean(self, item):
        pass


class OttawaParcelQuery(MultipleResultsQuery):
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
    http://maps.ottawa.ca/ArcGIS/rest/services/
           compositeLocator/GeocodeServer/findAddressCandidates
    """
    provider = 'ottawa'
    method = 'parcel'

    _URL = 'http://maps.ottawa.ca/arcgis/rest/services/Property_Parcels/MapServer/find'
    _RESULT_CLASS = OttawaParcelResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    area = 2123
    length = 100
    frontage = 21
    location = '169 Carillon'
    g = OttawaParcelQuery(location, timeout=10.0)
    print('%s: %i x %i = %i' % (location, g.frontage, g.length, g.area))
    print('453 Booth: %i x %i = %i' % (frontage, length, area))
    print('%i x %i = %i' % (g.frontage - frontage, g.length - length, g.area - area))
