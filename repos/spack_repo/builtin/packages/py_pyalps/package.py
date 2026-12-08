# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyalps(PythonPackage):
    """Python bindings and tools for ALPS (Algorithms and Libraries for Physics
    Simulations), built against an installed ALPS SDK."""

    homepage = "https://alps.comp-phys.org"
    url = "https://github.com/ALPSim/ALPS/archive/refs/tags/v3.1.0.tar.gz"
    git = "https://github.com/ALPSim/ALPS.git"

    maintainers("Ooolab", "egull", "Sinan81")

    license("MIT", checked_by="egull")

    # Up to ALPS 3.0, pyalps is built and installed by the alps package itself.
    version("3.1.0", sha256="28075c2cab592aee336f87c36353e62f36a71584c70ce28d6c30b0d6dcff7ed2")

    build_directory = "python/pyalps"

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # The CMake project requires an ALPS SDK of exactly the same version
    for _v in ("3.1.0",):
        depends_on(f"alps@{_v}", type=("build", "link", "run"), when=f"@{_v}")

    depends_on("python@3.10:", type=("build", "link", "run"))
    depends_on("py-scikit-build-core@1: +pyproject", type="build")
    depends_on("cmake@3.27:", type="build")
    depends_on("ninja", type="build")
    # Pinned exactly upstream: downstream extensions share nanobind's internals ABI
    depends_on("py-nanobind@2.15.0", type="build", when="@3.1.0")

    depends_on("py-numpy@1.26:", type=("build", "run"))
    depends_on("py-scipy@1.13:", type=("build", "run"))
    depends_on("py-matplotlib@3.8:", type=("build", "run"))
    depends_on("py-lxml@5:", type=("build", "run"))

    def setup_build_environment(self, env):
        # pyproject.toml maps this to the ALPS CMake package directory
        env.set("ALPS_DIR", join_path(self.spec["alps"].prefix.share, "alps"))
        # The alps package installs the applications; don't copy them, and
        # their entry points, into the Python package as well
        env.set("PYALPS_BUNDLE_APPLICATIONS", "OFF")

    def config_settings(self, spec, prefix):
        return {
            "build.tool-args": f"-j{make_jobs}",
            "build.verbose": "true",
            "cmake.build-type": "Release",
        }
