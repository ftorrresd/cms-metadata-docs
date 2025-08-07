#!/usr/bin/env bash

action() {
    docker run \
        --rm -it \
        -v "${PWD}":/workdir \
        davidanson/markdownlint-cli2 
}
action "$@" 
