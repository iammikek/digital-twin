<!-- Source: PHP Documentation, php/doc-en, reference/fpm/functions/fpm-get-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fpm_get_status

Returns the current FPM pool status

# Description

    array fpm_get_status()

This function returns the full current FPM pool status as an associative array. It always returns the full status, including per-process status information. See the [FPM status page guide](#fpm.status) for further details.

Note that this function will only be defined if FPM is being used to serve the script.

# Parameters

# Return Values

Associative array containing the full FPM pool status,.
