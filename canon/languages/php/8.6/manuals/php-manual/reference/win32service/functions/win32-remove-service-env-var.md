<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-remove-service-env-var.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_remove_service_env_var

Remove a custom environment variables on service

# Description

    void win32_remove_service_env_var(string $servicename, string $varname)

Remove a custom environment variables `varname` on `servicename` service. This function work only for the local computer. Administrative privileges are required for this to succeed.

# Parameters

`servicename`  
The service name to remove environment variable.

`varname`  
The environment variable name.

# Return Values

# Errors/Exceptions

A `ValueError` is thrown if the value of `service` parameter is empty.

A `ValueError` is thrown if the value of `varname` parameter is empty.

A `Win32ServiceException` is thrown on error.

# See Also

`win32_get_service_env_vars`, `win32_add_service_env_var`
