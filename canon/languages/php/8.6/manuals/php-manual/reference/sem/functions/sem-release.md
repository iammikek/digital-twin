<!-- Source: PHP Documentation, php/doc-en, reference/sem/functions/sem-release.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sem_release

Release a semaphore

# Description

    bool sem_release(SysvSemaphore $semaphore)

`sem_release` releases the semaphore if it is currently acquired by the calling process, otherwise a warning is generated.

After releasing the semaphore, `sem_acquire` may be called to re-acquire it.

# Parameters

`semaphore`  
A Semaphore as returned by `sem_get`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `semaphore` expects a `SysvSemaphore` instance now; previously, a `resource` was expected. |

# See Also

sem_get

sem_acquire
