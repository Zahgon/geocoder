#!/usr/bin/python
# coding: utf8
from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class YandexResult(OneResult):

    def __init__(self, json_content):
        self._meta_data = json_content['metaDataProperty']['GeocoderMetaData']
        super(YandexResult, self).__init__(json_content)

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
    def description(self):
        pass

    @property
    def address(self):
        pass

    @property
    def quality(self):
        pass

    @property
    def accuracy(self):
        pass

    @property
    def _country(self):
        pass

    @property
    def country(self):
        pass

    @property
    def country_code(self):
        pass

    @property
    def _administrativeArea(self):
        pass

    @property
    def state(self):
        pass

    @property
    def _subAdministrativeArea(self):
        pass

    @property
    def county(self):
        pass

    @property
    def _locality(self):
        pass

    @property
    def city(self):
        pass

    @property
    def _thoroughfare(self):
        pass

    @property
    def street(self):
        pass

    @property
    def _premise(self):
        pass

    @property
    def housenumber(self):
        pass


class YandexQuery(MultipleResultsQuery):
    """
    Yandex
    ======
    Yandex (Russian: Ð¯Ð½Ð´ÐµÐºÑ�) is a Russian Internet company
    which operates the largest search engine in Russia with
    about 60% market share in that country.

    The Yandex home page has been rated as the most popular website in Russia.

    Params
    ------
    :param location: Your search location you want geocoded.
    :param lang: Chose the following language:
        > ru-RU â€” Russian (by default)
        > uk-UA â€” Ukrainian
        > be-BY â€” Belarusian
        > en-US â€” American English
        > en-BR â€” British English
        > tr-TR â€” Turkish (only for maps of Turkey)
    :param kind: Type of toponym (only for reverse geocoding):
        > house - house or building
        > street - street
        > metro - subway station
        > district - city district
        > locality - locality (city, town, village, etc.)

    References
    ----------
    API Reference: http://api.yandex.com/maps/doc/geocoder/desc/concepts/input_params.xml
    """
    provider = 'yandex'
    method = 'geocode'

    _URL = 'https://geocode-maps.yandex.ru/1.x/'
    _RESULT_CLASS = YandexResult
    _KEY_MANDATORY = False

    def _build_params(self, location, provider_key, **kwargs):
        pass

    def _adapt_results(self, json_response):
        pass


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = YandexQuery('1552 Payette dr., Ottawa', maxRows=3)
    g.debug()
