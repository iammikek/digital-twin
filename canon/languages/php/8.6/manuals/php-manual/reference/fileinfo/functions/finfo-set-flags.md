<!-- Source: PHP Documentation, php/doc-en, reference/fileinfo/functions/finfo-set-flags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

finfo_set_flags

finfo::set_flags

Set libmagic configuration options

# Description

    true finfo_set_flags(finfo $finfo, int $flags)

    true finfo::set_flags(int $flags)

This function sets various Fileinfo options. Options can be set also directly in `finfo_open` or other Fileinfo functions.

# Parameters

`finfo`  

`flags`  
One or disjunction of more [Fileinfo constants](#fileinfo.constants).

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
