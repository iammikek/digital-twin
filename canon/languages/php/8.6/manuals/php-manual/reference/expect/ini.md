<!-- Source: PHP Documentation, php/doc-en, reference/expect/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

In order to configure expect extension, there are configuration options in the [configuration file](#configuration.file) `php.ini`.

| Name                                      | Default | Changeable | Changelog |
|-------------------------------------------|---------|------------|-----------|
| [expect.timeout](#ini.expect.timeout)     | "10"    | `INI_ALL`  |           |
| [expect.loguser](#ini.expect.loguser)     | "1"     | `INI_ALL`  |           |
| [expect.logfile](#ini.expect.logfile)     | ""      | `INI_ALL`  |           |
| [expect.match_max](#ini.expect.match-max) | ""      | `INI_ALL`  |           |

Expect Configure Options

`expect.timeout` `int`  
The timeout period for waiting for the data, when using the `expect_expectl` function.

A value of "-1" disables a timeout from occurring.

> [!NOTE]
> A value of "0" causes the `expect_expectl` function to return immediately.

`expect.loguser` `bool`  
Whether expect should send any output from the spawned process to stdout. Since interactive programs typically echo their input, this usually suffices to show both sides of the conversation.

`expect.logfile` `string`  
Name of the file, where the output from the spawned process will be written. If this file doesn't exist, it will be created.

> [!NOTE]
> If this configuration is not empty, the output is written regardless of the value of [expect.loguser](#ini.expect.loguser).

`expect.match_max` `int`  
Changes default size (2000 bytes) of the buffer used to match asterisks in patterns.
