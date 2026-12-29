let tag = gh_tag("coreboot/coreboot");
rpm.version(tag);
if rpm.changed() {}
    rpm.submodules(gh_submodules("coreboot/coreboot", tag), #{
        ignore: ["3rdparty/amd_blobs", "3rdparty/arm-trusted-firmware", "3rdparty/blobs", "3rdparty/cmocka", "3rdparty/ffs", "3rdparty/fsp", "3rdparty/intel-microcode", "3rdparty/intel-sec-tools", "3rdparty/libgfxinit", "3rdparty/libhwbase", "3rdparty/open-power-signing-utils", "3rdparty/opensbi", "3rdparty/qc_blobs", "3rdparty/stm", "src/vendorcode/amd/opensil/genoa_poc/opensil", "src/vendorcode/amd/opensil/phoenix_poc/opensil", "src/vendorcode/amd/opensil/turin_poc/opensil", "util/goswid", "util/nvidia/cbootimage"],
    });
}
