<!-- Source: PHP Documentation, php/doc-en, reference/rpminfo/functions/rpmgetsymlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rpmgetsymlink

Get target of a symlink

# Description

    string rpmgetsymlink(string $path, string $name)

Get target of a symlink.

# Parameters

`path`  
Path of the RPM file.

`name`  
Name of the symlink file.

# Return Values

A `string` with target of the symlink, `null` on error, or an empty string if not a symlink.
