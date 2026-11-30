<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/ob-get-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ob_get_status

Get status of output buffers

# Description

    array ob_get_status([bool $full_status = false])

`ob_get_status` returns status information on either the top level output buffer or all active output buffer levels if `full_status` is set to `true`.

# Parameters

`full_status`  
`true` to return all active output buffer levels. If `false` or not set, only the top level output buffer is returned.

# Return Values

If `full_status` is omitted or `false` a simple array holding status information on the active output level is returned.

If `full_status` is `true` an array with one element for each active output buffer level is returned. The output level is used as key of the top level array and each array element itself is another array holding status information on one active output level.

An empty array is returned if output buffering is not turned on.

\
**`ob_get_status` return array elements**\
**Key:** name\
**Value:** Name of active output handler (see the return values of `ob_list_handlers` for details)\
**Key:** type\
**Value:** `0` (internal handler) or `1` (user supplied handler)\
**Key:** flags\
**Value:** Bitmask of flags set by `ob_start`, the type of output handler (see above) and the status of the buffering process ([ `PHP_OUTPUT_HANDLER_*` ](#outcontrol.constants.flags-returned-by-handler) constants). If the handler successfully processed the buffer and did not return `false`, `PHP_OUTPUT_HANDLER_STARTED` and `PHP_OUTPUT_HANDLER_PROCESSED` will be set. If the handler failed while processing the buffer or returned `false`, `PHP_OUTPUT_HANDLER_STARTED` and `PHP_OUTPUT_HANDLER_DISABLED` will be set.\
**Key:** level\
**Value:** Output nesting level (zero based). Note that the value returned for the same level by `ob_get_level` is off by one. The first level is `0` for `ob_get_status`, and `1` for `ob_get_level`.\
**Key:** chunk_size\
**Value:** Chunk size in bytes. Set by `ob_start` or [output_buffering](#ini.output-buffering) is enabled and its value is set to a positive integer\
**Key:** buffer_size\
**Value:** Currently allocated size of the output buffer in bytes. It starts at `16384` bytes with the default `chunk_size`, or at `chunk_size` rounded up to the next multiple of `4096` when one is given, and grows in multiples of `4096` as more output is buffered. This is not the amount of data in the buffer (see `buffer_used`).\
**Key:** buffer_used\
**Value:** Size of data in output buffer in bytes (the same as the integer return value of `ob_get_length`)\

# Examples

<div class="example">

<div class="title">

Array returned when `full_status` is `false`

</div>

    Array
    (
        [name] => URL-Rewriter
        [type] => 0
        [flags] => 112
        [level] => 2
        [chunk_size] => 0
        [buffer_size] => 16384
        [buffer_used] => 1024
    )

        

</div>

<div class="example">

<div class="title">

Array returned when `full_status` is `true`

</div>

    Array
    (
        [0] => Array
            (
                [name] => default output handler
                [type] => 0
                [flags] => 112
                [level] => 1
                [chunk_size] => 0
                [buffer_size] => 16384
                [buffer_used] => 2048
            )

        [1] => Array
            (
                [name] => URL-Rewriter
                [type] => 0
                [flags] => 112
                [level] => 2
                [chunk_size] => 0
                [buffer_size] => 16384
                [buffer_used] => 1024
            )

    )

        

</div>

# See Also

`ob_get_level`, `ob_list_handlers`, `ob_get_length`, `ob_start`
