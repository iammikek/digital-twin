<!-- Source: PHP Documentation, php/doc-en, reference/imap/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [imap.enable_insecure_rsh](#ini.imap.enable-insecure-rsh) | "0" | `INI_SYSTEM` | Available as of PHP 7.1.25, 7.2.13 and 7.3.0. Formerly, it was implicitly enabled. |

IMAP Configure Options

`imap.enable_insecure_rsh` `bool`  
Establishing a connection to a server may invoke `rsh` or `ssh` commands, unless this `php.ini` option is disabled.

> [!WARNING]
> Neither PHP nor the IMAP library filter mailbox names before passing them to `rsh` or `ssh` commands, thus passing untrusted data to this function without disabling this `php.ini` option is *insecure*.
