SHELL = /bin/bash

.DELETE_ON_ERROR:
.PHONY: setup compile load

setup:
	@vivado -mode batch -source setup.tcl

compile: setup
	@vivado -mode batch -source compile.tcl

load: compile
	@vivado -mode batch -source spi_program.tcl
