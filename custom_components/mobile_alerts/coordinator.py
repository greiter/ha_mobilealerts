"""Data update coordinator for the MobileAlerts integration."""
from __future__ import annotations

import logging

from mobilealerts import Gateway, Sensor, SensorHandler

from .base import MobileAlertesBaseCoordinator
from .binary_sensor import create_binary_sensor_entities
from .sensor import create_sensor_entities

_LOGGER = logging.getLogger(__name__)


class MobileAlertesDataCoordinator(MobileAlertesBaseCoordinator, SensorHandler):
    """Class to manage MobileAlerts data."""

    @property
    def gateway(self) -> Gateway:
        return self._gateway
    
    async def sensor_added(self, sensor: Sensor) -> None:
        _LOGGER.debug("sensor_added %r", sensor)

        if self._binary_sensor_add_entities is not None:
            entities = create_binary_sensor_entities(self, sensor)
            self._binary_sensor_add_entities(entities, True)
            self.add_entities(entities)

        if self._sensor_add_entities is not None:
            entities = create_sensor_entities(self, sensor)
            self._sensor_add_entities(entities, True)
            self.add_entities(entities)

        self.hass.config_entries.async_update_entry(self._entry)

    async def sensor_updated(self, sensor: Sensor) -> None:
        _LOGGER.debug("sensor_updated %r", sensor)
        self.async_set_updated_data({})
