let tags = gh_tags("StardustXR/server");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
