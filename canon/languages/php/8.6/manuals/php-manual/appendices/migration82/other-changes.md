<!-- Source: PHP Documentation, php/doc-en, appendices/migration82/other-changes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Other Changes

## Core changes

The `iterable` type is now a built-in compile time alias for `arrayTraversable`. Error messages relating to `iterable` will therefore now use `array|Traversable`. Type Reflection is preserved for single `iterable` (and `?iterable`) to produce a `ReflectionNamedType` with name `iterable`, however usage of `iterable` in union types will be converted to `array|Traversable`.

The date format of sent cookies is now `'D, d M Y H:i:s \G\M\T'`; previously it was `'D, d-M-Y H:i:s T'`.

## Changes in SAPI Modules

### CLI

The STDOUT, STDERR and STDIN streams are no longer closed on resource destruction which is mostly when the CLI finishes. It is however still possible to explicitly close those streams using `fclose` and similar.

## Changed Functions

### Core

The `strcmp`, `strcasecmp`, `strncmp`, `strncasecmp`, and `substr_compare` functions, using binary safe string comparison is no longer guaranteed to return `strlen($string1) - strlen($string2)` when string lengths are not equal, but may now return `-1` or `1` instead. Instead of depending on any concrete value, the return value should be compared to `0`.

### DBA

`dba_open` and `dba_popen` now have the following enforced signature:

    resource dba_open(string $path, string $mode, [string $handler = null], [int $permission = 0644], [int $map_size = 0], [int $flags = null])

`dba_fetch`'s optional skip argument is now at the end in line with PHP userland semantics. Its signature is now:

    string dba_fetch(string $key, resource $handle, int $skip)

The overloaded signature:

    string dba_fetch(string $key, int $skip, resource $handle)

is still accepted, but it is recommended to use the new standard variant.

### Random

`random_bytes` and `random_int` now throw a `\Random\RandomException` on CSPRNG failures. Previously a plain `\Exception` was thrown instead.

### SPL

The `iterator` parameter of `iterator_to_array` and `iterator_count` is widened to `iterable` from `Iterator`, allowing arrays to be passed.

## Other Changes to Extensions

### Date

The properties of `DatePeriod` are now properly declared.

Default timezone will fall back to UTC if the [date.timezone](#ini.date.timezone) ini setting is not set.

### Intl

Instances of `IntlBreakIterator`, `IntlRuleBasedBreakIterator`, `IntlCodePointBreakIterator`, `IntlPartsIterator`, `IntlCalendar`, `Collator`, `IntlIterator`, `UConverter`, `IntlDateFormatter`, `IntlDatePatternGenerator`, `MessageFormatter`, `ResourceBundle`, `Spoofchecker`, `IntlTimeZone`, and `Transliterator` are no longer serializable. Previously, they could be serialized, but unserialization yielded unusable objects or failed.

### MySQLi

The support for libmysql has been removed and it is no longer possible to compile mysqli with libmysql. From now on, the mysqli extension can be compiled only with mysqlnd. All libmysql features unavailable in mysqlnd have been removed: The reconnect property of `mysqli_driver`, The [mysqli.reconnect](#ini.mysqli.reconnect) INI directive, The `MYSQLI_IS_MARIADB` constant has been deprecated

### OCI8

The minimum Oracle Client library version required is now 11.2.

### PCRE

NUL characters (`\0`) in pattern strings are now supported.

### Session

Trying to change the [session.cookie_samesite](#ini.session.cookie-samesite) INI directive while the session is active or output has already been sent will now fail and emit a warning. This aligns the behaviour with all other session INI settings.

### SQLite3

[sqlite3.defensive](#ini.sqlite3.defensive) is now `INI_USER`.

### Standard

`getimagesize` now reports the actual image dimensions, bits and channels of AVIF images. Previously, the dimensions have been reported as 0x0, and bits and channels have not been reported at all.

### Tidy

The properties of the `tidy` class are now properly declared. And those of the `tidyNode` class are now properly declared as readonly.

### Zip

The Zip extension has been updated to version 1.20.0, which adds the following methods: ZipArchive::clearError, ZipArchive::getStreamName, ZipArchive::getStreamIndex

## Changes to INI File Handling

Support for binary (`0b`/`0B`) and octal (`0o`/`0O`) prefixes has been added to integer INI settings. Integer INI settings that start with a zero (`0`) continue to be interpreted as an octal integer.

Parsing of some ill-formatted values will now trigger a warning when this was silently ignored before. For backwards compatibility, interpretation of these values has not changed. This affects the following settings: [bcmath.scale](#ini.bcmath.scale), [com.code_page](#ini.com.code-page), [default_socket_timeout](#ini.default-socket-timeout), [fiber.stack_size](#ini.fiber.stack-size), [hard_timeout](#ini.hard-timeout), [intl.error_level](#ini.intl.error-level), [ldap.max_links](#ini.ldap.max_links), [max_input_nesting_level](#ini.max-input-nesting-level), [max_input_vars](#ini.max-input-vars), [mbstring.regex_retry_limit](#ini.mbstring.regex-retry-limit), [mbstring.regex_stack_limit](#ini.mbstring.regex-stack-limit), [mysqli.allow_local_infile](#ini.mysqli.allow-local-infile), [mysqli.allow_persistent](#ini.mysqli.allow-persistent), [mysqli.default_port](#ini.mysqli.default-port), [mysqli.max_links](#ini.mysqli.max-links), [mysqli.max_persistent](#ini.mysqli.max-persistent), [mysqli.rollback_on_cached_plink](#ini.mysqli.rollback-on-cached-plink), [mysqlnd.log_mask](#ini.mysqlnd.log-mask), [mysqlnd.mempool_default_size](#ini.mysqlnd.mempool-default-size), [mysqlnd.net_read_buffer_size](#ini.mysqlnd.net-read-buffer-size), [mysqlnd.net_read_timeout](#ini.mysqlnd.net-read-timeout), [oci8.default_prefetch](#ini.oci8.default-prefetch), [oci8.max_persistent](#ini.oci8.max-persistent), [oci8.persistent_timeout](#ini.oci8.persistent-timeout), [oci8.ping_interval](#ini.oci8.ping-interval), [oci8.prefetch_lob_size](#ini.oci8.prefetch-lob-size), [oci8.privileged_connect](#ini.oci8.privileged-connect), [oci8.statement_cache_size](#ini.oci8.statement-cache-size), [odbc.allow_persistent](#ini.uodbc.allow-persistent), [odbc.check_persistent](#ini.uodbc.check-persistent), [odbc.max_persistent](#ini.uodbc.max-persistent), [odbc.max_links](#ini.uodbc.max-links), [odbc.defaultbinmode](#ini.uodbc.defaultbinmode), [odbc.default_cursortype](#ini.uodbc.defaultcursortype), [odbc.defaultlrl](#ini.uodbc.defaultlrl), [opcache.consistency_checks](#ini.opcache.consistency-checks), [opcache.file_update_protection](#ini.opcache.file_update_protection), [opcache.force_restart_timeout](#ini.opcache.force-restart-timeout), [opcache.interned_strings_buffer](#ini.opcache.interned-strings-buffer), [opcache.jit_bisect_limit](#ini.opcache.jit-bisect-limit), [opcache.jit_blacklist_root_trace](#ini.opcache.jit-blacklist-root-trace), [opcache.jit_blacklist_side_trace](#ini.opcache.jit-blacklist-side-trace), [opcache.jit_debug](#ini.opcache.jit-debug), [opcache.jit_hot_func](#ini.opcache.jit-hot-func), [opcache.jit_hot_loop](#ini.opcache.jit-hot-loop), [opcache.jit_hot_return](#ini.opcache.jit-hot-return), [opcache.jit_hot_side_exit](#ini.opcache.jit-hot-side-exit), [opcache.jit_max_exit_counters](#ini.opcache.jit-max-exit-counters), [opcache.jit_max_loop_unrolls](#ini.opcache.jit-max-loop-unrolls), [opcache.jit_max_polymorphic_calls](#ini.opcache.jit-max-polymorphic-calls), [opcache.jit_max_recursive_calls](#ini.opcache.jit-max-recursive-calls), [opcache.jit_max_recursive_returns](#ini.opcache.jit-max-recursive-return), [opcache.jit_max_root_traces](#ini.opcache.jit-max-root-traces), [opcache.jit_max_side_traces](#ini.opcache.jit-max-side-traces), [opcache.log_verbosity_level](#ini.opcache.log-verbosity-level), [opcache.max_file_size](#ini.opcache.max-file-size), [opcache.opt_debug_level](#ini.opcache.opt_debug_level), [opcache.optimization_level](#ini.opcache.optimization-level), [opcache.revalidate_freq](#ini.opcache.revalidate-freq), [output_buffering](#ini.output-buffering), [pcre.backtrack_limit](#ini.pcre.backtrack-limit), [pcre.recursion_limit](#ini.pcre.recursion-limit), [pgsql.max_links](#ini.pgsql.max-links), [pgsql.max_persistent](#ini.pgsql.max-persistent), [post_max_size](#ini.post-max-size), [realpath_cache_size](#ini.realpath-cache-size), [realpath_cache_ttl](#ini.realpath-cache-ttl), [session.cache_expire](#ini.session.cache-expire), [session.cookie_lifetime](#ini.session.cookie-lifetime), [session.gc_divisor](#ini.session.gc-divisor), [session.gc_maxlifetime](#ini.session.gc-maxlifetime), [session.gc_probability](#ini.session.gc-probability), [soap.wsdl_cache_limit](#ini.soap.wsdl-cache-limit), [soap.wsdl_cache_ttl](#ini.soap.wsdl-cache-ttl), [unserialize_max_depth](#ini.unserialize-max-depth), [upload_max_filesize](#ini.upload-max-filesize), [user_ini.cache_ttl](#ini.user-ini.cache-ttl), [xmlrpc_error_number](#ini.xmlrpc-error-number), [zend.assertions](#ini.zend.assertions), [zlib.output_compression_level](#ini.zlib.output-compression-level)
