<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-get-service-env-vars.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_get_service_env_vars

Read all custom environment variables on service

# Description

    array win32_get_service_env_vars(string $servicename)

Read all custom environment variables on `servicename` service. This function work only for the local computer. Administrative privileges are required for this to succeed.

# Parameters

`servicename`  
The service name to read environment variables.

# Return Values

Return an `array` with variable name in key and variable value in value.

# Errors/Exceptions

A `ValueError` is thrown if the value of `service` parameter is empty.

A `Win32ServiceException` is thrown on error.

# See Also

`win32_add_service_env_var`, `win32_remove_service_env_var`
