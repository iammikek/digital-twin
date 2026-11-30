<!-- Source: PHP Documentation, php/doc-en, reference/sem/functions/shm-remove-var.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shm_remove_var

Removes a variable from shared memory

# Description

    bool shm_remove_var(SysvSharedMemory $shm, int $key)

Removes a variable with a given `key` and frees the occupied memory.

# Parameters

`shm`  
A shared memory segment obtained from `shm_attach`.

`key`  
The variable key.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `shm` expects a `SysvSharedMemory` instance now; previously, a `resource` was expected. |

# See Also

shm_remove
