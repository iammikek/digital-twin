<!-- Source: PHP Documentation, php/doc-en, reference/sem/functions/shm-detach.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shm_detach

Disconnects from shared memory segment

# Description

    true shm_detach(SysvSharedMemory $shm)

`shm_detach` disconnects from the shared memory given by the `shm` created by `shm_attach`. Remember, that shared memory still exist in the Unix system and the data is still present.

# Parameters

`shm`  
A shared memory segment obtained from `shm_attach`.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The return type is `true` now; previously, it was `bool`. |
| 8.0.0 | `shm` expects a `SysvSharedMemory` instance now; previously, a `resource` was expected. |

# See Also

shm_attach

shm_remove

shm_remove_var
