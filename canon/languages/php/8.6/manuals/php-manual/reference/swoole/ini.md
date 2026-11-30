<!-- Source: PHP Documentation, php/doc-en, reference/swoole/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [swoole.enable_library](#ini.swoole.enable-library) | On | `INI_ALL` |  |
| [swoole.enable_fiber_mock](#ini.swoole.enable-fiber-mock) | Off | `INI_ALL` |  |
| [swoole.enable_preemptive_scheduler](#ini.swoole.enable-preemptive-scheduler) | Off | `INI_ALL` |  |
| [swoole.display_errors](#ini.swoole.display-errors) | On | `INI_ALL` |  |
| [swoole.use_shortname](#ini.swoole.use-shortname) | On | `INI_SYSTEM` |  |
| [swoole.unixsock_buffer_size](#ini.swoole.unixsock-buffer-size) | 8388608 | `INI_ALL` |  |

Swoole Configure Options

`swoole.enable_library` `string`  
Enable/disable the extension's built-in library.

`swoole.enable_fiber_mock` `string`  
Enable/disable use the xdebug extension to debug Swoole programs.

`swoole.enable_preemptive_scheduler` `string`  
Prevent some coroutines from consuming CPU time for too long in a tight loop (10ms of CPU time), preventing other coroutines from getting scheduled.

`swoole.display_errors` `string`  
Enable/disable displaying Swoole error messages.

`swoole.use_shortname` `string`  
Enable/disable short aliases.

`swoole.unixsock_buffer_size` `int`  
Set the size of the Socket buffer for inter-process communication.
