<!-- Source: PHP Documentation, php/doc-en, reference/sem/functions/shm-has-var.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shm_has_var

Check whether a specific entry exists

# Description

    bool shm_has_var(SysvSharedMemory $shm, int $key)

Checks whether a specific key exists inside a shared memory segment.

# Parameters

`shm`  
A shared memory segment obtained from `shm_attach`.

`key`  
The variable key.

# Return Values

Returns `true` if the entry exists, otherwise `false`

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `shm` expects a `SysvSharedMemory` instance now; previously, a `resource` was expected. |

# See Also

shm_get_var

shm_put_var
