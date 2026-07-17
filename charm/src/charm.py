#!/usr/bin/env python3
# Copyright 2026 Canonical Ltd.
# See LICENSE file for licensing details.

"""Flask Charm entrypoint."""

import logging
import typing

import ops
from pydantic import Field

import paas_charm.flask
from paas_charm.flask.charm import FlaskConfig

logger = logging.getLogger(__name__)


class HttpbinFlaskConfig(FlaskConfig):
    """Flask config extended with httpbin-specific options."""

    max_content_length: int | None = Field(alias="max-content-length", default=None, gt=0)


class HttpbinCharm(paas_charm.flask.Charm):
    """Flask Charm service."""

    framework_config_class = HttpbinFlaskConfig

    def __init__(self, *args: typing.Any) -> None:
        """Initialize the instance.

        Args:
            args: passthrough to CharmBase.
        """
        super().__init__(*args)
        self.framework.observe(self.on.config_changed, self._on_httpbin_config_changed)

    def _on_httpbin_config_changed(self, _: ops.EventBase) -> None:
        """Ensure latest config is applied immediately to the workload process."""
        self.restart()


if __name__ == "__main__":
    ops.main(HttpbinCharm)
