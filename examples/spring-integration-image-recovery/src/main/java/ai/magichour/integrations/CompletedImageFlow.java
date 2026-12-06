package ai.magichour.integrations;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.file.Files;
import java.nio.file.Path;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.integration.config.EnableIntegration;
import org.springframework.integration.core.MessagingTemplate;
import org.springframework.integration.dsl.IntegrationFlow;
import org.springframework.integration.support.MessageBuilder;
import org.springframework.messaging.Message;
import org.springframework.messaging.MessageChannel;

@Configuration
@EnableIntegration
public class CompletedImageFlow {
    @Bean
    public IntegrationFlow recoverImageFlow() {
        return IntegrationFlow.from("recoverImage")
            .handle(String.class, (projectId, headers) -> recoverImage(projectId))
            .get();
    }

    private Path recoverImage(String projectId) {
        try {
            Path output = Files.createTempDirectory(Path.of(".").toAbsolutePath(), "magic-hour-image-")
                .resolve("image.png");
            var download = new ProcessBuilder(
                "mh", "image", "download", projectId, "--output", output.toString(), "--timeout", "60s"
            ).inheritIO().start();
            if (download.waitFor() != 0) {
                throw new IllegalStateException("Magic Hour could not recover the completed image");
            }
            return output;
        } catch (IOException error) {
            throw new UncheckedIOException(error);
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("The image recovery was interrupted", error);
        }
    }

    public static void main(String[] args) {
        if (args.length != 1 || !args[0].matches("[A-Za-z0-9]+")) {
            throw new IllegalArgumentException("Usage: CompletedImageFlow COMPLETED_IMAGE_PROJECT_ID");
        }

        try (var context = new AnnotationConfigApplicationContext(CompletedImageFlow.class)) {
            var template = new MessagingTemplate();
            template.setReceiveTimeout(65_000);
            MessageChannel channel = context.getBean("recoverImage", MessageChannel.class);
            Message<?> reply = template.sendAndReceive(channel, MessageBuilder.withPayload(args[0]).build());
            if (reply == null || !(reply.getPayload() instanceof Path image)) {
                throw new IllegalStateException("The Spring Integration flow returned no image");
            }
            System.out.println(image);
        }
    }
}
