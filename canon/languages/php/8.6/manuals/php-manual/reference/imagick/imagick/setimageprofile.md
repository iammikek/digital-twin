<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagick/setimageprofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Imagick::setImageProfile

Adds a named profile to the Imagick object

# Description

    bool Imagick::setImageProfile(string $name, string $profile)

Adds a named profile to the Imagick object. If a profile with the same name already exists, it is replaced. This method differs from the Imagick::ProfileImage() method in that it does not apply any CMS color profiles.

# Parameters

`name`  

`profile`  

# Return Values

# Errors/Exceptions
