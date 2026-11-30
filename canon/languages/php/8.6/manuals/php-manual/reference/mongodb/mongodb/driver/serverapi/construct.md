<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/serverapi/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ServerApi::\_\_construct

Create a new ServerApi instance

# Description

    MongoDB\Driver\ServerApi::__construct(string $version, [bool $strict = null], [bool $deprecationErrors = null])

Creates a new `MongoDB\Driver\ServerApi` instance used to declare an API version when creating a `MongoDB\Driver\Manager`.

# Parameters

`version`  
A server API version.

Supported API versions are provided as constants in `MongoDB\Driver\ServerApi`. The only supported API version is `MongoDB\Driver\ServerApi::V1`.

`strict`  
If the `strict` parameter is set to `true`, the server will yield an error for any command that is not part of the specified API version. If no value is provided, the server default value (`false`) is used.

`deprecationErrors`  
If the `deprecationErrors` parameter is set to `true`, the server will yield an error when using a command that is deprecated in the specified API version. If no value is provided, the server default value (`false`) is used.
