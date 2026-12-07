let tags = gh_tags("StardustXR/comet");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
