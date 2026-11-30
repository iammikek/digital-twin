<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [mailparse.def_charset](#ini.mailparse.def_charset) | "us-ascii" | `INI_SYSTEM` |  |

Mailparse Configure Options

`mailparse.def_charset` `string`  
The default character set.

## Resource Types

Mailparse defines the resource type `mailparse_mail_structure`, which is returned by `mailparse_msg_create` and `mailparse_msg_parse_file`.
