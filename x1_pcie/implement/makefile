SHELL = /bin/bash

.DELETE_ON_ERROR:
.PHONY: setup compile load

setup:
	@vivado -mode batch -source setup.tcl

compile:
	@vivado -mode batch -source compile.tcl

load:
	@vivado -mode batch -source spi_program.tcl

help:
	@echo "Available targets for this makefile are:"
	@echo ""
	@echo "'setup': Initialize the build."
	@echo "'compile': Build the design."
	@echo "'load': Flash the bitfile to the SPI."
